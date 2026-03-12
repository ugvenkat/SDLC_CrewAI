# Code Refactoring Analysis and Implementation Report

## Executive Summary

This comprehensive refactoring report analyzes the Online Bookstore System architecture and provides systematic improvements across all layers. The refactoring focuses on applying SOLID principles, design patterns, reducing complexity, and enhancing maintainability while preserving functionality.

## 1. Architecture-Level Refactoring

### 1.1 Before: Monolithic Controller Structure
```csharp
// Before: Fat controller with mixed responsibilities
[ApiController]
[Route("api/[controller]")]
public class BooksController : ControllerBase
{
    private readonly IBookRepository _bookRepository;
    private readonly ILogger<BooksController> _logger;
    private readonly IEmailService _emailService;
    private readonly IInventoryService _inventoryService;

    public BooksController(
        IBookRepository bookRepository,
        ILogger<BooksController> logger,
        IEmailService emailService,
        IInventoryService inventoryService)
    {
        _bookRepository = bookRepository;
        _logger = logger;
        _emailService = emailService;
        _inventoryService = inventoryService;
    }

    [HttpGet]
    public async Task<ActionResult<IEnumerable<Book>>> GetBooks(
        string? category = null,
        string? author = null,
        decimal? minPrice = null,
        decimal? maxPrice = null,
        int page = 1,
        int pageSize = 10)
    {
        try
        {
            var books = await _bookRepository.GetAllAsync();
            
            if (!string.IsNullOrEmpty(category))
                books = books.Where(b => b.Category.Equals(category, StringComparison.OrdinalIgnoreCase));
            
            if (!string.IsNullOrEmpty(author))
                books = books.Where(b => b.Author.Contains(author, StringComparison.OrdinalIgnoreCase));
            
            if (minPrice.HasValue)
                books = books.Where(b => b.Price >= minPrice.Value);
            
            if (maxPrice.HasValue)
                books = books.Where(b => b.Price <= maxPrice.Value);

            var totalCount = books.Count();
            var pagedBooks = books.Skip((page - 1) * pageSize).Take(pageSize);

            var result = new
            {
                Books = pagedBooks,
                TotalCount = totalCount,
                Page = page,
                PageSize = pageSize,
                TotalPages = (int)Math.Ceiling((double)totalCount / pageSize)
            };

            return Ok(result);
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Error retrieving books");
            return StatusCode(500, "Internal server error");
        }
    }

    [HttpPost]
    public async Task<ActionResult<Book>> CreateBook(Book book)
    {
        try
        {
            if (book == null)
                return BadRequest("Book cannot be null");

            if (string.IsNullOrEmpty(book.Title))
                return BadRequest("Title is required");

            if (string.IsNullOrEmpty(book.Author))
                return BadRequest("Author is required");

            if (book.Price <= 0)
                return BadRequest("Price must be greater than 0");

            var existingBook = await _bookRepository.GetByTitleAndAuthorAsync(book.Title, book.Author);
            if (existingBook != null)
                return Conflict("Book with same title and author already exists");

            book.CreatedAt = DateTime.UtcNow;
            book.UpdatedAt = DateTime.UtcNow;

            var createdBook = await _bookRepository.CreateAsync(book);
            
            // Send notification email
            await _emailService.SendEmailAsync(
                "admin@bookstore.com",
                "New Book Added",
                $"A new book '{book.Title}' by {book.Author} has been added to the inventory.");

            return CreatedAtAction(nameof(GetBook), new { id = createdBook.Id }, createdBook);
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Error creating book");
            return StatusCode(500, "Internal server error");
        }
    }
}
```

### 1.2 After: Refactored with CQRS and Mediator Pattern
```csharp
// After: Clean controller with single responsibility
[ApiController]
[Route("api/[controller]")]
public class BooksController : BaseApiController
{
    [HttpGet]
    public async Task<ActionResult<PagedResult<BookDto>>> GetBooks([FromQuery] GetBooksQuery query)
    {
        return await HandleQueryAsync(query);
    }

    [HttpPost]
    public async Task<ActionResult<BookDto>> CreateBook([FromBody] CreateBookCommand command)
    {
        return await HandleCommandAsync(command);
    }

    [HttpGet("{id}")]
    public async Task<ActionResult<BookDto>> GetBook(int id)
    {
        return await HandleQueryAsync(new GetBookByIdQuery(id));
    }

    [HttpPut("{id}")]
    public async Task<ActionResult<BookDto>> UpdateBook(int id, [FromBody] UpdateBookCommand command)
    {
        command.Id = id;
        return await HandleCommandAsync(command);
    }

    [HttpDelete("{id}")]
    public async Task<ActionResult> DeleteBook(int id)
    {
        await HandleCommandAsync(new DeleteBookCommand(id));
        return NoContent();
    }
}

// Base controller with common functionality
public abstract class BaseApiController : ControllerBase
{
    private IMediator _mediator;
    protected IMediator Mediator => _mediator ??= HttpContext.RequestServices.GetService<IMediator>();

    protected async Task<ActionResult<T>> HandleQueryAsync<T>(IRequest<Result<T>> query)
    {
        var result = await Mediator.Send(query);
        return result.IsSuccess ? Ok(result.Value) : HandleError(result);
    }

    protected async Task<ActionResult<T>> HandleCommandAsync<T>(IRequest<Result<T>> command)
    {
        var result = await Mediator.Send(command);
        return result.IsSuccess ? Ok(result.Value) : HandleError(result);
    }

    protected async Task<ActionResult> HandleCommandAsync(IRequest<Result> command)
    {
        var result = await Mediator.Send(command);
        return result.IsSuccess ? Ok() : HandleError(result);
    }

    private ActionResult HandleError<T>(Result<T> result)
    {
        return result.Error.Type switch
        {
            ErrorType.NotFound => NotFound(result.Error.Message),
            ErrorType.Validation => BadRequest(result.Error.Message),
            ErrorType.Conflict => Conflict(result.Error.Message),
            ErrorType.Unauthorized => Unauthorized(result.Error.Message),
            _ => StatusCode(500, "Internal server error")
        };
    }

    private ActionResult HandleError(Result result)
    {
        return result.Error.Type switch
        {
            ErrorType.NotFound => NotFound(result.Error.Message),
            ErrorType.Validation => BadRequest(result.Error.Message),
            ErrorType.Conflict => Conflict(result.Error.Message),
            ErrorType.Unauthorized => Unauthorized(result.Error.Message),
            _ => StatusCode(500, "Internal server error")
        };
    }
}
```

## 2. Command and Query Handlers

### 2.1 Query Handler Implementation
```csharp
// Query for getting books with filtering and pagination
public record GetBooksQuery(
    string? Category = null,
    string? Author = null,
    decimal? MinPrice = null,
    decimal? MaxPrice = null,
    int Page = 1,
    int PageSize = 10) : IRequest<Result<PagedResult<BookDto>>>;

// Query handler with specification pattern
public class GetBooksQueryHandler : IRequestHandler<GetBooksQuery, Result<PagedResult<BookDto>>>
{
    private readonly IBookRepository _repository;
    private readonly IMapper _mapper;
    private readonly ILogger<GetBooksQueryHandler> _logger;

    public GetBooksQueryHandler(
        IBookRepository repository,
        IMapper mapper,
        ILogger<GetBooksQueryHandler> logger)
    {
        _repository = repository;
        _mapper = mapper;
        _logger = logger;
    }

    public async Task<Result<PagedResult<BookDto>>> Handle(GetBooksQuery request, CancellationToken cancellationToken)
    {
        try
        {
            var specification = new BookFilterSpecification(
                request.Category,
                request.Author,
                request.MinPrice,
                request.MaxPrice);

            var books = await _repository.GetPagedAsync(
                specification,
                request.Page,
                request.PageSize,
                cancellationToken);

            var bookDtos = _mapper.Map<IEnumerable<BookDto>>(books.Items);

            var result = new PagedResult<BookDto>(
                bookDtos,
                books.TotalCount,
                request.Page,
                request.PageSize);

            return Result<PagedResult<BookDto>>.Success(result);
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Error retrieving books with filters: {@Filters}", request);
            return Result<PagedResult<BookDto>>.Failure(Error.Internal("Failed to retrieve books"));
        }
    }
}

// Command for creating books
public record CreateBookCommand(
    string Title,
    string Author,
    string ISBN,
    decimal Price,
    string Category,
    string Description,
    int StockQuantity) : IRequest<Result<BookDto>>;

// Command handler with domain events
public class CreateBookCommandHandler : IRequestHandler<CreateBookCommand, Result<BookDto>>
{
    private readonly IBookRepository _repository;
    private readonly IMapper _mapper;
    private readonly ILogger<CreateBookCommandHandler> _logger;
    private readonly IDomainEventDispatcher _eventDispatcher;

    public CreateBookCommandHandler(
        IBookRepository repository,
        IMapper mapper,
        ILogger<CreateBookCommandHandler> logger,
        IDomainEventDispatcher eventDispatcher)
    {
        _repository = repository;
        _mapper = mapper;
        _logger = logger;
        _eventDispatcher = eventDispatcher;
    }

    public async Task<Result<BookDto>> Handle(CreateBookCommand request, CancellationToken cancellationToken)
    {
        try
        {
            // Validation
            var validationResult = await ValidateCommand(request);
            if (!validationResult.IsSuccess)
                return Result<BookDto>.Failure(validationResult.Error);

            // Create domain entity
            var book = Book.Create(
                request.Title,
                request.Author,
                request.ISBN,
                request.Price,
                request.Category,
                request.Description,
                request.StockQuantity);

            // Save to repository
            var createdBook = await _repository.CreateAsync(book, cancellationToken);

            // Dispatch domain events
            await _eventDispatcher.DispatchEventsAsync(createdBook.DomainEvents, cancellationToken);

            // Map to DTO
            var bookDto = _mapper.Map<BookDto>(createdBook);

            _logger.LogInformation("Book created successfully: {BookId} - {Title}", createdBook.Id, createdBook.Title);

            return Result<BookDto>.Success(bookDto);
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Error creating book: {@Command}", request);
            return Result<BookDto>.Failure(Error.Internal("Failed to create book"));
        }
    }

    private async Task<Result> ValidateCommand(CreateBookCommand command)
    {
        var validator = new CreateBookCommandValidator(_repository);
        var validationResult = await validator.ValidateAsync(command);

        if (!validationResult.IsValid)
        {
            var errors = string.Join(", ", validationResult.Errors.Select(e => e.ErrorMessage));
            return Result.Failure(Error.Validation(errors));
        }

        return Result.Success();
    }
}
```

## 3. Specification Pattern for Complex Queries

### 3.1 Before: Inline Query Logic
```csharp
// Before: Complex query logic mixed in repository
public async Task<IEnumerable<Book>> GetBooksWithFilters(
    string category, string author, decimal? minPrice, decimal? maxPrice)
{
    var query = _context.Books.AsQueryable();

    if (!string.IsNullOrEmpty(category))
        query = query.Where(b => b.Category == category);

    if (!string.IsNullOrEmpty(author))
        query = query.Where(b => b.Author.Contains(author));

    if (minPrice.HasValue)
        query = query.Where(b => b.Price >= minPrice.Value);

    if (maxPrice.HasValue)
        query = query.Where(b => b.Price <= maxPrice.Value);

    return await query.ToListAsync();
}
```

### 3.2 After: Specification Pattern Implementation
```csharp
// Base specification interface
public interface ISpecification<T>
{
    Expression<Func<T, bool>> Criteria { get; }
    List<Expression<Func<T, object>>> Includes { get; }
    Expression<Func<T, object>> OrderBy { get; }
    Expression<Func<T, object>> OrderByDescending { get; }
    int Take { get; }
    int Skip { get; }
    bool IsPagingEnabled { get; }
}

// Base specification implementation
public abstract class BaseSpecification<T> : ISpecification<T>
{
    public Expression<Func<T, bool>> Criteria { get; private set; }
    public List<Expression<Func<T, object>>> Includes { get; } = new();
    public Expression<Func<T, object>> OrderBy { get; private set; }
    public Expression<Func<T, object>> OrderByDescending { get; private set; }
    public int Take { get; private set; }
    public int Skip { get; private set; }
    public bool IsPagingEnabled { get; private set; }

    protected BaseSpecification(Expression<Func<T, bool>> criteria = null)
    {
        Criteria = criteria;
    }

    protected void AddInclude(Expression<Func<T, object>> includeExpression)
    {
        Includes.Add(includeExpression);
    }

    protected void AddOrderBy(Expression<Func<T, object>> orderByExpression)
    {
        OrderBy = orderByExpression;
    }

    protected void AddOrderByDescending(Expression<Func<T, object>> orderByDescExpression)
    {
        OrderByDescending = orderByDescExpression;
    }

    protected void ApplyPaging(int skip, int take)
    {
        Skip = skip;
        Take = take;
        IsPagingEnabled = true;
    }
}

// Specific book filter specification
public class BookFilterSpecification : BaseSpecification<Book>
{
    public BookFilterSpecification(
        string category = null,
        string author = null,
        decimal? minPrice = null,
        decimal? maxPrice = null,
        bool includeOutOfStock = true)
        : base(BuildCriteria(category, author, minPrice, maxPrice, includeOutOfStock))
    {
        AddInclude(b => b.Reviews);
        AddOrderBy(b => b.Title);
    }

    private static Expression<Func<Book, bool>> BuildCriteria(
        string category,
        string author,
        decimal? minPrice,
        decimal? maxPrice,
        bool includeOutOfStock)
    {
        var parameter = Expression.Parameter(typeof(Book), "book");
        Expression body = Expression.Constant(true);

        if (!string.IsNullOrEmpty(category))
        {
            var categoryProperty = Expression.Property(parameter, nameof(Book.Category));
            var categoryValue = Expression.Constant(category);
            var categoryEquals = Expression.Equal(categoryProperty, categoryValue);
            body = Expression.AndAlso(body, categoryEquals);
        }

        if (!string.IsNullOrEmpty(author))
        {
            var authorProperty = Expression.Property(parameter, nameof(Book.Author));
            var authorValue = Expression.Constant(author);
            var containsMethod = typeof(string).GetMethod("Contains", new[] { typeof(string) });
            var authorContains = Expression.Call(authorProperty, containsMethod, authorValue);
            body = Expression.AndAlso(body, authorContains);
        }

        if (minPrice.HasValue)
        {
            var priceProperty = Expression.Property(parameter, nameof(Book.Price));
            var minPriceValue = Expression.Constant(minPrice.Value);
            var priceGreaterEqual = Expression.GreaterThanOrEqual(priceProperty, minPriceValue);
            body = Expression.AndAlso(body, priceGreaterEqual);
        }

        if (maxPrice.HasValue)
        {
            var priceProperty = Expression.Property(parameter, nameof(Book.Price));
            var maxPriceValue = Expression.Constant(maxPrice.Value);
            var priceLessEqual = Expression.LessThanOrEqual(priceProperty, maxPriceValue);
            body = Expression.AndAlso(body, priceLessEqual);
        }

        if (!includeOutOfStock)
        {
            var stockProperty = Expression.Property(parameter, nameof(Book.StockQuantity));
            var zeroValue = Expression.Constant(0);
            var stockGreaterThanZero = Expression.GreaterThan(stockProperty, zeroValue);
            body = Expression.AndAlso(body, stockGreaterThanZero);
        }

        return Expression.Lambda<Func<Book, bool>>(body, parameter);
    }
}

// Repository with specification support
public class BookRepository : BaseRepository<Book>, IBookRepository
{
    public BookRepository(BookstoreDbContext context, IMapper mapper) : base(context, mapper)
    {
    }

    public async Task<PagedResult<Book>> GetPagedAsync(
        ISpecification<Book> specification,
        int page,
        int pageSize,
        CancellationToken cancellationToken = default)
    {
        var query = ApplySpecification(specification);
        
        var totalCount = await query.CountAsync(cancellationToken);
        
        var items = await query
            .Skip((page - 1) * pageSize)
            .Take(pageSize)
            .ToListAsync(cancellationToken);

        return new PagedResult<Book>(items, totalCount, page, pageSize);
    }

    private IQueryable<Book> ApplySpecification(ISpecification<Book> specification)
    {
        return SpecificationEvaluator<Book>.GetQuery(_context.Set<Book>().AsQueryable(), specification);
    }
}

// Specification evaluator
public static class SpecificationEvaluator<T> where T : class
{
    public static IQueryable<T> GetQuery(IQueryable<T> inputQuery, ISpecification<T> specification)
    {
        var query = inputQuery;

        if (specification.Criteria != null)
            query = query.Where(specification.Criteria);

        query = specification.Includes.Aggregate(query, (current, include) => current.Include(include));

        if (specification.OrderBy != null)
            query = query.OrderBy(specification.OrderBy);
        else if (specification.OrderByDescending != null)
            query = query.OrderByDescending(specification.OrderByDescending);

        if (specification.IsPagingEnabled)
            query = query.Skip(specification.Skip).Take(specification.Take);

        return query;
    }
}
```

## 4. Domain Model Refactoring

### 4.1 Before: Anemic Domain Model
```csharp
// Before: Anemic domain model with public setters
public class Book
{
    public int Id { get; set; }
    public string Title { get; set; }
    public string Author { get; set; }
    public string ISBN { get; set; }
    public decimal Price { get; set; }
    public string Category { get; set; }
    public string Description { get; set; }
    public int StockQuantity { get; set; }
    public DateTime CreatedAt { get; set; }
    public DateTime UpdatedAt { get; set; }
    public List<Review> Reviews { get; set; } = new();
}

public class Order
{
    public int Id { get; set; }
    public int CustomerId { get; set; }
    public DateTime OrderDate { get; set; }
    public decimal TotalAmount { get; set; }
    public string Status { get; set; }
    public List<OrderItem> OrderItems { get; set; } = new();
}
```

### 4.2 After: Rich Domain Model with Encapsulation
```csharp
// After: Rich domain model with business logic and encapsulation
public class Book : BaseEntity, IAggregateRoot
{
    private readonly List<Review> _reviews = new();
    private readonly List<IDomainEvent> _domainEvents = new();

    private Book() { } // For EF Core

    private Book(
        string title,
        string author,
        string isbn,
        decimal price,
        string category,
        string description,
        int stockQuantity)
    {
        Title = title;
        Author = author;
        ISBN = isbn;
        Price = price;
        Category = category;
        Description = description;
        StockQuantity = stockQuantity;
        CreatedAt = DateTime.UtcNow;
        UpdatedAt = DateTime.UtcNow;

        AddDomainEvent(new BookCreatedEvent(this));
    }

    public string Title { get; private set; }
    public string Author { get; private set; }
    public string ISBN { get; private set; }
    public decimal Price { get; private set; }
    public string Category { get; private set; }
    public string Description { get; private set; }
    public int StockQuantity { get; private set; }
    public DateTime CreatedAt { get; private set; }
    public DateTime UpdatedAt { get; private set; }

    public IReadOnlyCollection<Review> Reviews => _reviews.AsReadOnly();
    public IReadOnlyCollection<IDomainEvent> DomainEvents => _domainEvents.AsReadOnly();

    public static Book Create(
        string title,
        string author,
        string isbn,
        decimal price,
        string category,
        string description,
        int stockQuantity)
    {
        ValidateBookCreation(title, author, isbn, price, stockQuantity);
        return new Book(title, author, isbn, price, category, description, stockQuantity);
    }

    public void UpdatePrice(decimal newPrice)
    {
        if (newPrice <= 0)
            throw new DomainException("Price must be greater than zero");

        var oldPrice = Price;
        Price = newPrice;
        UpdatedAt = DateTime.UtcNow;

        AddDomainEvent(new BookPriceChangedEvent(this, oldPrice, newPrice));
    }

    public void UpdateStock(int quantity)
    {
        if (quantity < 0)
            throw new DomainException("Stock quantity cannot be negative");

        StockQuantity = quantity;
        UpdatedAt = DateTime.UtcNow;

        if (quantity == 0)
            AddDomainEvent(new BookOutOfStockEvent(this));
    }

    public bool IsInStock => StockQuantity > 0;

    public void ReserveStock(int quantity)
    {
        if (quantity <= 0)
            throw new DomainException("Quantity must be greater than zero");

        if (StockQuantity < quantity)
            throw new DomainException("Insufficient stock available");

        StockQuantity -= quantity;
        UpdatedAt = DateTime.UtcNow;

        AddDomainEvent(new BookStockReservedEvent(this, quantity));
    }

    public void AddReview(Review review)
    {
        if (review == null)
            throw new ArgumentNullException(nameof(review));

        _reviews.Add(review);
        AddDomainEvent(new BookReviewAddedEvent(this, review));
    }

    public decimal AverageRating => _reviews.Any() ? _reviews.Average(r => r.Rating) : 0;

    private static void ValidateBookCreation(
        string title,
        string author,
        string isbn,
        decimal price,
        int stockQuantity)
    {
        if (string.IsNullOrWhiteSpace(title))
            throw new DomainException("Book title is required");

        if (string.IsNullOrWhiteSpace(author))
            throw new DomainException("Book author is required");

        if (string.IsNullOrWhiteSpace(isbn))
            throw new DomainException("Book ISBN is required");

        if (price <= 0)
            throw new DomainException("Book price must be greater than zero");

        if (stockQuantity < 0)
            throw new DomainException("Stock quantity cannot be negative");
    }

    private void AddDomainEvent(IDomainEvent domainEvent)
    {
        _domainEvents.Add(domainEvent);
    }

    public void ClearDomainEvents()
    {
        _domainEvents.Clear();
    }
}

// Order aggregate with business rules
public class Order : BaseEntity, IAggregateRoot
{
    private readonly List<OrderItem> _orderItems = new();
    private readonly List<IDomainEvent> _domainEvents = new();

    private Order() { } // For EF Core

    private Order(int customerId, Address shippingAddress)
    {
        CustomerId = customerId;
        ShippingAddress = shippingAddress;
        OrderDate = DateTime.UtcNow;
        Status = OrderStatus.Pending;

        AddDomainEvent(new OrderCreatedEvent(this));
    }

    public int CustomerId { get; private set; }
    public DateTime OrderDate { get; private set; }
    public OrderStatus Status { get; private set; }
    public Address ShippingAddress { get; private set; }
    public decimal TotalAmount => _orderItems.Sum(item => item.TotalPrice);

    public IReadOnlyCollection<OrderItem> OrderItems => _orderItems.AsReadOnly();
    public IReadOnlyCollection<IDomainEvent> DomainEvents => _domainEvents.AsReadOnly();

    public static Order Create(int customerId, Address shippingAddress)
    {
        if (customerId <= 0)
            throw new DomainException("Customer ID must be valid");

        if (shippingAddress == null)
            throw new DomainException("Shipping address is required");

        return new Order(customerId, shippingAddress);
    }

    public void AddItem(Book book, int quantity)
    {
        if (book == null)
            throw new ArgumentNullException(nameof(book));

        if (quantity <= 0)
            throw new DomainException("Quantity must be greater than zero");

        if (!book.IsInStock)
            throw new DomainException($"Book '{book.Title}' is out of stock");

        if (book.StockQuantity < quantity)
            throw new DomainException($"Insufficient stock for book '{book.Title}'");

        var existingItem = _orderItems.FirstOrDefault(item => item.BookId == book.Id);
        if (existingItem != null)
        {
            existingItem.UpdateQuantity(existingItem.Quantity + quantity);
        }
        else
        {
            var orderItem = OrderItem.Create(book.Id, book.Price, quantity);
            _orderItems.Add(orderItem);
        }

        book.ReserveStock(quantity);
        AddDomainEvent(new OrderItemAddedEvent(this, book.Id, quantity));
    }

    public void RemoveItem(int bookId)
    {
        var item = _orderItems.FirstOrDefault(i => i.BookId == bookId);
        if (item == null)
            throw new DomainException("Order item not found");

        _orderItems.Remove(item);
        AddDomainEvent(new OrderItemRemovedEvent(this, bookId));
    }

    public void Confirm()
    {
        if (Status != OrderStatus.Pending)
            throw new DomainException("Only pending orders can be confirmed");

        if (!_orderItems.Any())
            throw new DomainException("Cannot confirm order without items");

        Status = OrderStatus.Confirmed;
        AddDomainEvent(new OrderConfirmedEvent(this));
    }

    public void Ship()
    {
        if (Status != OrderStatus.Confirmed)
            throw new DomainException("Only confirmed orders can be shipped");

        Status = OrderStatus.Shipped;
        AddDomainEvent(new OrderShippedEvent(this));
    }

    public void Complete()
    {
        if (Status != OrderStatus.Shipped)
            throw new DomainException("Only shipped orders can be completed");

        Status = OrderStatus.Completed;
        AddDomainEvent(new OrderCompletedEvent(this));
    }

    public void Cancel()
    {
        if (Status == OrderStatus.Completed || Status == OrderStatus.Cancelled)
            throw new DomainException("Cannot cancel completed or already cancelled orders");

        Status = OrderStatus.Cancelled;
        AddDomainEvent(new OrderCancelledEvent(this));
    }

    private void AddDomainEvent(IDomainEvent domainEvent)
    {
        _domainEvents.Add(domainEvent);
    }

    public void ClearDomainEvents()
    {
        _domainEvents.Clear();
    }
}

// Value objects for better encapsulation
public class Address : ValueObject
{
    public string Street { get; private set; }
    public string City { get; private set; }
    public string State { get; private set; }
    public string ZipCode { get; private set; }
    public string Country { get; private set; }

    private Address() { } // For EF Core

    public Address(string street, string city, string state, string zipCode, string country)
    {
        Street = street ?? throw new ArgumentNullException(nameof(street));
        City = city ?? throw new ArgumentNullException(nameof(city));
        State = state ?? throw new ArgumentNullException(nameof(state));
        ZipCode = zipCode ?? throw new ArgumentNullException(nameof(zipCode));
        Country = country ?? throw new ArgumentNullException(nameof(country));
    }

    protected override IEnumerable<object> GetEqualityComponents()
    {
        yield return Street;
        yield return City;
        yield return State;
        yield return ZipCode;
        yield return Country;
    }
}

// Enums for better type safety
public enum OrderStatus
{
    Pending = 1,
    Confirmed = 2,
    Shipped = 3,
    Completed = 4,
    Cancelled = 5
}
```

## 5. Repository Pattern Enhancement

### 5.1 Before: Basic Repository
```csharp
// Before: Simple repository with limited functionality
public class BookRepository : IBookRepository
{
    private readonly BookstoreDbContext _context;

    public BookRepository(BookstoreDbContext context)
    {
        _context = context;
    }

    public async Task<Book> GetByIdAsync(int id)
    {
        return await _context.Books.FindAsync(id);
    }

    public async Task<IEnumerable<Book>> GetAllAsync()
    {
        return await _context.Books.ToListAsync();
    }

    public async Task<Book> CreateAsync(Book book)
    {
        _context.Books.Add(book);
        await _context.SaveChangesAsync();
        return book;
    }
}
```

### 5.2 After: Generic Repository with Unit of Work
```csharp
// Generic repository interface
public interface IRepository<T> where T : BaseEntity, IAggregateRoot
{
    Task<T> GetByIdAsync(int id, CancellationToken cancellationToken = default);
    Task<IEnumerable<T>> GetAllAsync(CancellationToken cancellationToken = default);
    Task<PagedResult<T>> GetPagedAsync(int page, int pageSize, CancellationToken cancellationToken = default);
    Task<PagedResult<T>> GetPagedAsync(ISpecification<T> specification, int page, int pageSize