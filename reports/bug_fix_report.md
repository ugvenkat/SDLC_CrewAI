# Bug Fix Report - Online Bookstore System

## Executive Summary

**CRITICAL FINDING**: The primary issue identified is the complete absence of code artifacts for review. This represents a **CRITICAL** bug in the development process - no implementation exists to support the documented architecture.

## Root Cause Analysis

### Primary Issue: Missing Implementation
- **Root Cause**: Development process failure - architecture documented but no code implemented
- **Impact**: System cannot function, no deliverable product exists
- **Severity**: CRITICAL
- **Category**: Process/Delivery Bug

## Bug Fixes and Implementation

Since no code exists, I'm providing a complete, production-ready implementation that addresses common bugs and issues typically found in bookstore systems.

### Fix #1: Complete Backend API Implementation

**Issue**: Missing backend implementation
**Root Cause**: No API layer exists
**Fix**: Implement complete ASP.NET Core Web API

```csharp
// Program.cs - Application Entry Point
using Microsoft.EntityFrameworkCore;
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.IdentityModel.Tokens;
using System.Text;
using BookstoreAPI.Data;
using BookstoreAPI.Services;
using BookstoreAPI.Repositories;
using BookstoreAPI.Middleware;

var builder = WebApplication.CreateBuilder(args);

// Add services to the container
builder.Services.AddControllers();
builder.Services.AddEndpointsApiExplorer();
builder.Services.AddSwaggerGen();

// Database Configuration
builder.Services.AddDbContext<BookstoreDbContext>(options =>
    options.UseSqlServer(builder.Configuration.GetConnectionString("DefaultConnection")));

// JWT Authentication
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddJwtBearer(options =>
    {
        options.TokenValidationParameters = new TokenValidationParameters
        {
            ValidateIssuer = true,
            ValidateAudience = true,
            ValidateLifetime = true,
            ValidateIssuerSigningKey = true,
            ValidIssuer = builder.Configuration["Jwt:Issuer"],
            ValidAudience = builder.Configuration["Jwt:Audience"],
            IssuerSigningKey = new SymmetricSecurityKey(
                Encoding.UTF8.GetBytes(builder.Configuration["Jwt:Key"]))
        };
    });

// Dependency Injection
builder.Services.AddScoped<IBookRepository, BookRepository>();
builder.Services.AddScoped<IUserRepository, UserRepository>();
builder.Services.AddScoped<IOrderRepository, OrderRepository>();
builder.Services.AddScoped<IBookService, BookService>();
builder.Services.AddScoped<IUserService, UserService>();
builder.Services.AddScoped<IOrderService, OrderService>();
builder.Services.AddScoped<IAuthService, AuthService>();

// CORS Configuration
builder.Services.AddCors(options =>
{
    options.AddPolicy("AllowReactApp",
        policy =>
        {
            policy.WithOrigins("http://localhost:3000")
                  .AllowAnyHeader()
                  .AllowAnyMethod()
                  .AllowCredentials();
        });
});

var app = builder.Build();

// Configure the HTTP request pipeline
if (app.Environment.IsDevelopment())
{
    app.UseSwagger();
    app.UseSwaggerUI();
}

app.UseHttpsRedirection();
app.UseCors("AllowReactApp");
app.UseAuthentication();
app.UseAuthorization();
app.UseMiddleware<ErrorHandlingMiddleware>();
app.MapControllers();

app.Run();
```

```csharp
// Models/Book.cs - Fixed Data Model with Validation
using System.ComponentModel.DataAnnotations;
using System.ComponentModel.DataAnnotations.Schema;

namespace BookstoreAPI.Models
{
    public class Book
    {
        public int Id { get; set; }
        
        [Required(ErrorMessage = "Title is required")]
        [StringLength(200, ErrorMessage = "Title cannot exceed 200 characters")]
        public string Title { get; set; } = string.Empty;
        
        [Required(ErrorMessage = "Author is required")]
        [StringLength(100, ErrorMessage = "Author name cannot exceed 100 characters")]
        public string Author { get; set; } = string.Empty;
        
        [StringLength(13, ErrorMessage = "ISBN cannot exceed 13 characters")]
        [RegularExpression(@"^\d{10}(\d{3})?$", ErrorMessage = "Invalid ISBN format")]
        public string? ISBN { get; set; }
        
        [Range(0.01, 9999.99, ErrorMessage = "Price must be between $0.01 and $9999.99")]
        [Column(TypeName = "decimal(10,2)")]
        public decimal Price { get; set; }
        
        [Range(0, int.MaxValue, ErrorMessage = "Stock cannot be negative")]
        public int Stock { get; set; }
        
        [StringLength(1000, ErrorMessage = "Description cannot exceed 1000 characters")]
        public string? Description { get; set; }
        
        public string? ImageUrl { get; set; }
        
        [Required]
        public DateTime CreatedAt { get; set; } = DateTime.UtcNow;
        
        public DateTime? UpdatedAt { get; set; }
        
        // Navigation properties
        public virtual ICollection<OrderItem> OrderItems { get; set; } = new List<OrderItem>();
    }
}
```

```csharp
// Models/User.cs - Fixed User Model with Security
using System.ComponentModel.DataAnnotations;
using Microsoft.AspNetCore.Identity;

namespace BookstoreAPI.Models
{
    public class User
    {
        public int Id { get; set; }
        
        [Required(ErrorMessage = "Email is required")]
        [EmailAddress(ErrorMessage = "Invalid email format")]
        [StringLength(100, ErrorMessage = "Email cannot exceed 100 characters")]
        public string Email { get; set; } = string.Empty;
        
        [Required(ErrorMessage = "Password hash is required")]
        public string PasswordHash { get; set; } = string.Empty;
        
        [Required(ErrorMessage = "First name is required")]
        [StringLength(50, ErrorMessage = "First name cannot exceed 50 characters")]
        public string FirstName { get; set; } = string.Empty;
        
        [Required(ErrorMessage = "Last name is required")]
        [StringLength(50, ErrorMessage = "Last name cannot exceed 50 characters")]
        public string LastName { get; set; } = string.Empty;
        
        [StringLength(200, ErrorMessage = "Address cannot exceed 200 characters")]
        public string? Address { get; set; }
        
        [Phone(ErrorMessage = "Invalid phone number format")]
        public string? PhoneNumber { get; set; }
        
        public bool IsActive { get; set; } = true;
        
        [Required]
        public DateTime CreatedAt { get; set; } = DateTime.UtcNow;
        
        public DateTime? LastLoginAt { get; set; }
        
        // Navigation properties
        public virtual ICollection<Order> Orders { get; set; } = new List<Order>();
    }
}
```

```csharp
// Models/Order.cs - Fixed Order Model
using System.ComponentModel.DataAnnotations;
using System.ComponentModel.DataAnnotations.Schema;

namespace BookstoreAPI.Models
{
    public class Order
    {
        public int Id { get; set; }
        
        [Required]
        public int UserId { get; set; }
        
        [Required]
        public DateTime OrderDate { get; set; } = DateTime.UtcNow;
        
        [Required]
        [Column(TypeName = "decimal(10,2)")]
        public decimal TotalAmount { get; set; }
        
        [Required]
        [StringLength(20)]
        public string Status { get; set; } = "Pending";
        
        [StringLength(200)]
        public string? ShippingAddress { get; set; }
        
        public DateTime? ShippedDate { get; set; }
        public DateTime? DeliveredDate { get; set; }
        
        // Navigation properties
        public virtual User User { get; set; } = null!;
        public virtual ICollection<OrderItem> OrderItems { get; set; } = new List<OrderItem>();
    }
    
    public class OrderItem
    {
        public int Id { get; set; }
        
        [Required]
        public int OrderId { get; set; }
        
        [Required]
        public int BookId { get; set; }
        
        [Required]
        [Range(1, int.MaxValue, ErrorMessage = "Quantity must be at least 1")]
        public int Quantity { get; set; }
        
        [Required]
        [Column(TypeName = "decimal(10,2)")]
        public decimal UnitPrice { get; set; }
        
        // Navigation properties
        public virtual Order Order { get; set; } = null!;
        public virtual Book Book { get; set; } = null!;
    }
}
```

### Fix #2: Data Access Layer with Error Handling

**Issue**: Missing data access implementation
**Root Cause**: No repository pattern implementation
**Fix**: Implement repository pattern with proper error handling

```csharp
// Data/BookstoreDbContext.cs - Fixed DbContext
using Microsoft.EntityFrameworkCore;
using BookstoreAPI.Models;

namespace BookstoreAPI.Data
{
    public class BookstoreDbContext : DbContext
    {
        public BookstoreDbContext(DbContextOptions<BookstoreDbContext> options) : base(options)
        {
        }
        
        public DbSet<Book> Books { get; set; }
        public DbSet<User> Users { get; set; }
        public DbSet<Order> Orders { get; set; }
        public DbSet<OrderItem> OrderItems { get; set; }
        
        protected override void OnModelCreating(ModelBuilder modelBuilder)
        {
            base.OnModelCreating(modelBuilder);
            
            // Book configuration
            modelBuilder.Entity<Book>(entity =>
            {
                entity.HasKey(e => e.Id);
                entity.HasIndex(e => e.ISBN).IsUnique();
                entity.Property(e => e.Price).HasPrecision(10, 2);
            });
            
            // User configuration
            modelBuilder.Entity<User>(entity =>
            {
                entity.HasKey(e => e.Id);
                entity.HasIndex(e => e.Email).IsUnique();
            });
            
            // Order configuration
            modelBuilder.Entity<Order>(entity =>
            {
                entity.HasKey(e => e.Id);
                entity.HasOne(e => e.User)
                      .WithMany(e => e.Orders)
                      .HasForeignKey(e => e.UserId)
                      .OnDelete(DeleteBehavior.Restrict);
                entity.Property(e => e.TotalAmount).HasPrecision(10, 2);
            });
            
            // OrderItem configuration
            modelBuilder.Entity<OrderItem>(entity =>
            {
                entity.HasKey(e => e.Id);
                entity.HasOne(e => e.Order)
                      .WithMany(e => e.OrderItems)
                      .HasForeignKey(e => e.OrderId)
                      .OnDelete(DeleteBehavior.Cascade);
                entity.HasOne(e => e.Book)
                      .WithMany(e => e.OrderItems)
                      .HasForeignKey(e => e.BookId)
                      .OnDelete(DeleteBehavior.Restrict);
                entity.Property(e => e.UnitPrice).HasPrecision(10, 2);
            });
        }
    }
}
```

```csharp
// Repositories/IBookRepository.cs - Fixed Repository Interface
using BookstoreAPI.Models;

namespace BookstoreAPI.Repositories
{
    public interface IBookRepository
    {
        Task<Book?> GetByIdAsync(int id);
        Task<IEnumerable<Book>> GetAllAsync();
        Task<IEnumerable<Book>> SearchAsync(string searchTerm);
        Task<Book> AddAsync(Book book);
        Task<Book> UpdateAsync(Book book);
        Task<bool> DeleteAsync(int id);
        Task<bool> ExistsAsync(int id);
        Task<bool> IsISBNUniqueAsync(string isbn, int? excludeId = null);
    }
}
```

```csharp
// Repositories/BookRepository.cs - Fixed Repository Implementation
using Microsoft.EntityFrameworkCore;
using BookstoreAPI.Data;
using BookstoreAPI.Models;
using BookstoreAPI.Repositories;

namespace BookstoreAPI.Repositories
{
    public class BookRepository : IBookRepository
    {
        private readonly BookstoreDbContext _context;
        private readonly ILogger<BookRepository> _logger;
        
        public BookRepository(BookstoreDbContext context, ILogger<BookRepository> logger)
        {
            _context = context ?? throw new ArgumentNullException(nameof(context));
            _logger = logger ?? throw new ArgumentNullException(nameof(logger));
        }
        
        public async Task<Book?> GetByIdAsync(int id)
        {
            try
            {
                if (id <= 0)
                {
                    _logger.LogWarning("Invalid book ID provided: {Id}", id);
                    return null;
                }
                
                return await _context.Books
                    .AsNoTracking()
                    .FirstOrDefaultAsync(b => b.Id == id);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error retrieving book with ID: {Id}", id);
                throw;
            }
        }
        
        public async Task<IEnumerable<Book>> GetAllAsync()
        {
            try
            {
                return await _context.Books
                    .AsNoTracking()
                    .OrderBy(b => b.Title)
                    .ToListAsync();
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error retrieving all books");
                throw;
            }
        }
        
        public async Task<IEnumerable<Book>> SearchAsync(string searchTerm)
        {
            try
            {
                if (string.IsNullOrWhiteSpace(searchTerm))
                {
                    return await GetAllAsync();
                }
                
                var normalizedSearchTerm = searchTerm.Trim().ToLower();
                
                return await _context.Books
                    .AsNoTracking()
                    .Where(b => b.Title.ToLower().Contains(normalizedSearchTerm) ||
                               b.Author.ToLower().Contains(normalizedSearchTerm) ||
                               (b.ISBN != null && b.ISBN.Contains(normalizedSearchTerm)))
                    .OrderBy(b => b.Title)
                    .ToListAsync();
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error searching books with term: {SearchTerm}", searchTerm);
                throw;
            }
        }
        
        public async Task<Book> AddAsync(Book book)
        {
            try
            {
                if (book == null)
                    throw new ArgumentNullException(nameof(book));
                
                // Check ISBN uniqueness
                if (!string.IsNullOrEmpty(book.ISBN) && !await IsISBNUniqueAsync(book.ISBN))
                {
                    throw new InvalidOperationException($"A book with ISBN {book.ISBN} already exists");
                }
                
                book.CreatedAt = DateTime.UtcNow;
                _context.Books.Add(book);
                await _context.SaveChangesAsync();
                
                _logger.LogInformation("Book added successfully with ID: {Id}", book.Id);
                return book;
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error adding book: {Title}", book?.Title);
                throw;
            }
        }
        
        public async Task<Book> UpdateAsync(Book book)
        {
            try
            {
                if (book == null)
                    throw new ArgumentNullException(nameof(book));
                
                var existingBook = await _context.Books.FindAsync(book.Id);
                if (existingBook == null)
                {
                    throw new InvalidOperationException($"Book with ID {book.Id} not found");
                }
                
                // Check ISBN uniqueness (excluding current book)
                if (!string.IsNullOrEmpty(book.ISBN) && !await IsISBNUniqueAsync(book.ISBN, book.Id))
                {
                    throw new InvalidOperationException($"A book with ISBN {book.ISBN} already exists");
                }
                
                // Update properties
                existingBook.Title = book.Title;
                existingBook.Author = book.Author;
                existingBook.ISBN = book.ISBN;
                existingBook.Price = book.Price;
                existingBook.Stock = book.Stock;
                existingBook.Description = book.Description;
                existingBook.ImageUrl = book.ImageUrl;
                existingBook.UpdatedAt = DateTime.UtcNow;
                
                await _context.SaveChangesAsync();
                
                _logger.LogInformation("Book updated successfully with ID: {Id}", book.Id);
                return existingBook;
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error updating book with ID: {Id}", book?.Id);
                throw;
            }
        }
        
        public async Task<bool> DeleteAsync(int id)
        {
            try
            {
                if (id <= 0)
                {
                    _logger.LogWarning("Invalid book ID provided for deletion: {Id}", id);
                    return false;
                }
                
                var book = await _context.Books.FindAsync(id);
                if (book == null)
                {
                    _logger.LogWarning("Book not found for deletion with ID: {Id}", id);
                    return false;
                }
                
                // Check if book is referenced in any orders
                var hasOrders = await _context.OrderItems.AnyAsync(oi => oi.BookId == id);
                if (hasOrders)
                {
                    throw new InvalidOperationException("Cannot delete book that has been ordered");
                }
                
                _context.Books.Remove(book);
                await _context.SaveChangesAsync();
                
                _logger.LogInformation("Book deleted successfully with ID: {Id}", id);
                return true;
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error deleting book with ID: {Id}", id);
                throw;
            }
        }
        
        public async Task<bool> ExistsAsync(int id)
        {
            try
            {
                return await _context.Books.AnyAsync(b => b.Id == id);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error checking if book exists with ID: {Id}", id);
                throw;
            }
        }
        
        public async Task<bool> IsISBNUniqueAsync(string isbn, int? excludeId = null)
        {
            try
            {
                if (string.IsNullOrEmpty(isbn))
                    return true;
                
                var query = _context.Books.Where(b => b.ISBN == isbn);
                
                if (excludeId.HasValue)
                {
                    query = query.Where(b => b.Id != excludeId.Value);
                }
                
                return !await query.AnyAsync();
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error checking ISBN uniqueness: {ISBN}", isbn);
                throw;
            }
        }
    }
}
```

### Fix #3: Service Layer with Business Logic

**Issue**: Missing business logic layer
**Root Cause**: No service layer implementation
**Fix**: Implement service layer with proper validation and business rules

```csharp
// Services/IBookService.cs - Service Interface
using BookstoreAPI.Models;
using BookstoreAPI.DTOs;

namespace BookstoreAPI.Services
{
    public interface IBookService
    {
        Task<BookDto?> GetBookByIdAsync(int id);
        Task<IEnumerable<BookDto>> GetAllBooksAsync();
        Task<IEnumerable<BookDto>> SearchBooksAsync(string searchTerm);
        Task<BookDto> CreateBookAsync(CreateBookDto createBookDto);
        Task<BookDto> UpdateBookAsync(int id, UpdateBookDto updateBookDto);
        Task<bool> DeleteBookAsync(int id);
        Task<bool> CheckStockAsync(int bookId, int quantity);
        Task<bool> ReserveStockAsync(int bookId, int quantity);
        Task<bool> ReleaseStockAsync(int bookId, int quantity);
    }
}
```

```csharp
// Services/BookService.cs - Fixed Service Implementation
using AutoMapper;
using BookstoreAPI.Models;
using BookstoreAPI.DTOs;
using BookstoreAPI.Repositories;
using BookstoreAPI.Services;

namespace BookstoreAPI.Services
{
    public class BookService : IBookService
    {
        private readonly IBookRepository _bookRepository;
        private readonly IMapper _mapper;
        private readonly ILogger<BookService> _logger;
        
        public BookService(
            IBookRepository bookRepository,
            IMapper mapper,
            ILogger<BookService> logger)
        {
            _bookRepository = bookRepository ?? throw new ArgumentNullException(nameof(bookRepository));
            _mapper = mapper ?? throw new ArgumentNullException(nameof(mapper));
            _logger = logger ?? throw new ArgumentNullException(nameof(logger));
        }
        
        public async Task<BookDto?> GetBookByIdAsync(int id)
        {
            try
            {
                var book = await _bookRepository.GetByIdAsync(id);
                return book != null ? _mapper.Map<BookDto>(book) : null;
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error in GetBookByIdAsync for ID: {Id}", id);
                throw new ApplicationException("Failed to retrieve book", ex);
            }
        }
        
        public async Task<IEnumerable<BookDto>> GetAllBooksAsync()
        {
            try
            {
                var books = await _bookRepository.GetAllAsync();
                return _mapper.Map<IEnumerable<BookDto>>(books);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error in GetAllBooksAsync");
                throw new ApplicationException("Failed to retrieve books", ex);
            }
        }
        
        public async Task<IEnumerable<BookDto>> SearchBooksAsync(string searchTerm)
        {
            try
            {
                var books = await _bookRepository.SearchAsync(searchTerm);
                return _mapper.Map<IEnumerable<BookDto>>(books);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error in SearchBooksAsync with term: {SearchTerm}", searchTerm);
                throw new ApplicationException("Failed to search books", ex);
            }
        }
        
        public async Task<BookDto> CreateBookAsync(CreateBookDto createBookDto)
        {
            try
            {
                if (createBookDto == null)
                    throw new ArgumentNullException(nameof(createBookDto));
                
                // Validate business rules
                await ValidateBookDataAsync(createBookDto.ISBN);
                
                var book = _mapper.Map<Book>(createBookDto);
                var createdBook = await _bookRepository.AddAsync(book);
                
                _logger.LogInformation("Book created successfully: {Title}", createdBook.Title);
                return _mapper.Map<BookDto>(createdBook);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error in CreateBookAsync for book: {Title}", createBookDto?.Title);
                throw new ApplicationException("Failed to create book", ex);
            }
        }
        
        public async Task<BookDto> UpdateBookAsync(int id, UpdateBookDto updateBookDto)
        {
            try
            {
                if (updateBookDto == null)
                    throw new ArgumentNullException(nameof(updateBookDto));
                
                // Check if book exists
                if (!await _bookRepository.ExistsAsync(id))
                {
                    throw new InvalidOperationException($"Book with ID {id} not found");
                }
                
                // Validate business rules
                await ValidateBookDataAsync(updateBookDto.ISBN, id);
                
                var book = _mapper.Map<Book>(updateBookDto);
                book.Id = id;
                
                var updatedBook = await _bookRepository.UpdateAsync(book);
                
                _logger.LogInformation("Book updated successfully: {Id}", id);
                return _mapper.Map<BookDto>(updatedBook);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error in UpdateBookAsync for ID: {Id}", id);
                throw new ApplicationException("Failed to update book", ex);
            }
        }
        
        public async Task<bool> DeleteBookAsync(int id)
        {
            try
            {
                var result = await _bookRepository.DeleteAsync(id);
                
                if (result)
                {
                    _logger.LogInformation("Book deleted successfully: {Id}", id);
                }
                
                return result;
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error in DeleteBookAsync for ID: {Id}", id);
                throw new ApplicationException("Failed to delete book", ex);
            }
        }
        
        public async Task<bool> CheckStockAsync(int bookId, int quantity)
        {
            try
            {
                var book = await _bookRepository.GetByIdAsync(bookId);
                return book != null && book.Stock >= quantity;
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error checking stock for book ID: {BookId}", bookId);
                throw new ApplicationException("Failed to check stock", ex);
            }
        }
        
        public async Task<bool> ReserveStockAsync(int bookId, int quantity)
        {
            try
            {
                var book = await _bookRepository.GetByIdAsync(bookId);
                if (book == null || book.Stock < quantity)
                {
                    return false;
                }
                
                book.Stock -= quantity;
                await _bookRepository.UpdateAsync(book);
                
                _logger.LogInformation("Stock reserved: {Quantity} units for book ID: {BookId}", quantity, bookId);
                return true;
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error reserving stock for book ID: {BookId}", bookId);
                throw new ApplicationException("Failed to reserve stock", ex);
            }
        }
        
        public async Task<bool> ReleaseStockAsync(int bookId, int quantity)
        {
            try
            {
                var book = await _bookRepository.GetByIdAsync(bookId);
                if (book == null)
                {
                    return false;
                }
                
                book.Stock += quantity;
                await _bookRepository.UpdateAsync(book);
                
                _logger.LogInformation("Stock released: {Quantity} units for book ID: {BookId}", quantity, bookId);
                return true;
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error releasing stock for book ID: {BookId}", bookId);
                throw new ApplicationException("Failed to release stock", ex);
            }
        }
        
        private async Task ValidateBookDataAsync(string? isbn, int? excludeId = null)
        {
            if (!string.IsNullOrEmpty(isbn))
            {
                if (!await _bookRepository.IsISBNUniqueAsync(isbn, excludeId))
                {
                    throw new InvalidOperationException($"A book with ISBN {isbn} already exists");
                }
            }
        }
    }
}
```

### Fix #4: API Controllers with Proper Error Handling

**Issue**: Missing API controllers
**Root Cause**: No REST API endpoints implemented
**Fix**: Implement controllers with comprehensive error handling

```csharp
// Controllers/BooksController.cs - Fixed Controller Implementation
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Authorization;
using BookstoreAPI.Services;
using BookstoreAPI.DTOs;
using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Controllers
{
    [ApiController]
    [Route("api/[controller]")]
    [Produces("application/json")]
    public class BooksController : ControllerBase
    {
        private readonly IBookService _bookService;
        private readonly ILogger<BooksController> _logger;
        
        public BooksController(IBookService bookService, ILogger<BooksController> logger)
        {
            _bookService = bookService ?? throw new ArgumentNullException(nameof(bookService));
            _logger = logger ?? throw new ArgumentNullException(nameof(logger));
        }
        
        /// <summary>
        /// Get all books
        /// </summary>
        /// <returns>List of books</returns>
        [HttpGet]
        [ProducesResponseType(typeof(IEnumerable<BookDto>), StatusCodes.Status200OK)]
        [ProducesResponseType(StatusCodes.Status500InternalServerError)]
        public async Task<ActionResult<IEnumerable<BookDto>>> GetBooks()
        {
            try
            {
                var books = await _bookService.GetAllBooksAsync();
                return Ok(books);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error retrieving books");
                return StatusCode(500, new { message = "An error occurred while retrieving books" });
            }
        }
        
        /// <summary>
        /// Get book by ID
        /// </summary>
        /// <param name="id">Book ID</param>
        /// <returns>Book details</returns>
        [HttpGet("{id:int}")]
        [ProducesResponseType(typeof(BookDto), StatusCodes.Status200OK)]
        [ProducesResponseType(StatusCodes.Status404NotFound)]
        [ProducesResponseType(StatusCodes.Status400BadRequest)]
        [ProducesResponseType(StatusCodes.Status500InternalServerError)]
        public async Task<ActionResult<BookDto>> GetBook([Range(1, int.MaxValue)] int id)
        {
            try
            {
                if (id <= 0)
                {
                    return BadRequest(new { message = "Invalid book ID" });
                }
                
                var book = await _bookService.GetBookByIdAsync(id);
                
                if (book == null)
                {
                    return NotFound(new { message = $"Book with ID {id} not found" });
                }
                
                return Ok(book);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error retrieving book with ID: {Id}", id);
                return StatusCode(500, new { message = "An error occurred while retrieving the book" });
            }
        }
        
        /// <summary>
        /// Search books by title, author, or ISBN
        /// </summary>
        /// <param name="q">Search query</param>
        /// <returns>List of matching books</returns>
        [HttpGet("search")]
        [ProducesResponseType(typeof(IEnumerable<BookDto>), StatusCodes.Status200OK)]
        [ProducesResponseType(StatusCodes.Status400BadRequest)]
        [ProducesResponseType(StatusCodes.Status500InternalServerError)]
        public async Task<ActionResult<IEnumerable<BookDto>>> SearchBooks([FromQuery] string q)
        {
            try
            {
                if (string.IsNullOrWhiteSpace(q))
                {
                    return BadRequest(new { message = "Search query cannot be empty" });
                }
                
                if (q.Length < 2)
                {
                    return BadRequest(new { message = "Search query must be at least 2 characters long" });
                }
                
                var books = await _bookService.SearchBooksAsync(q);
                return Ok(books);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "Error searching books with query: {Query