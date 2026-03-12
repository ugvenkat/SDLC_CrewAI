**BookstoreAPI.Domain/BookstoreAPI.Domain.csproj**
```xml
<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <TargetFramework>net8.0</TargetFramework>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>enable</Nullable>
  </PropertyGroup>

</Project>
```

**BookstoreAPI.Domain/Common/BaseEntity.cs**
```csharp
namespace BookstoreAPI.Domain.Common;

public abstract class BaseEntity
{
    public Guid Id { get; protected set; }
    public DateTime CreatedAt { get; protected set; }
    public DateTime UpdatedAt { get; protected set; }
    public string CreatedBy { get; protected set; } = string.Empty;
    public string UpdatedBy { get; protected set; } = string.Empty;

    protected BaseEntity()
    {
        Id = Guid.NewGuid();
        CreatedAt = DateTime.UtcNow;
        UpdatedAt = DateTime.UtcNow;
    }

    protected BaseEntity(Guid id)
    {
        Id = id;
        CreatedAt = DateTime.UtcNow;
        UpdatedAt = DateTime.UtcNow;
    }

    public void UpdateTimestamp(string updatedBy)
    {
        UpdatedAt = DateTime.UtcNow;
        UpdatedBy = updatedBy;
    }

    public void SetCreatedBy(string createdBy)
    {
        CreatedBy = createdBy;
    }
}
```

**BookstoreAPI.Domain/Enums/UserRole.cs**
```csharp
namespace BookstoreAPI.Domain.Enums;

public enum UserRole
{
    Customer = 1,
    Admin = 2,
    SuperAdmin = 3
}
```

**BookstoreAPI.Domain/Enums/OrderStatus.cs**
```csharp
namespace BookstoreAPI.Domain.Enums;

public enum OrderStatus
{
    Pending = 1,
    Confirmed = 2,
    Processing = 3,
    Shipped = 4,
    Delivered = 5,
    Cancelled = 6,
    Returned = 7,
    Refunded = 8
}
```

**BookstoreAPI.Domain/Enums/PaymentStatus.cs**
```csharp
namespace BookstoreAPI.Domain.Enums;

public enum PaymentStatus
{
    Pending = 1,
    Processing = 2,
    Completed = 3,
    Failed = 4,
    Cancelled = 5,
    Refunded = 6
}
```

**BookstoreAPI.Domain/Enums/PaymentMethod.cs**
```csharp
namespace BookstoreAPI.Domain.Enums;

public enum PaymentMethod
{
    CreditCard = 1,
    DebitCard = 2,
    PayPal = 3,
    BankTransfer = 4
}
```

**BookstoreAPI.Domain/Enums/ReturnStatus.cs**
```csharp
namespace BookstoreAPI.Domain.Enums;

public enum ReturnStatus
{
    Requested = 1,
    Approved = 2,
    Rejected = 3,
    InTransit = 4,
    Received = 5,
    Processed = 6,
    Refunded = 7
}
```

**BookstoreAPI.Domain/Enums/NotificationType.cs**
```csharp
namespace BookstoreAPI.Domain.Enums;

public enum NotificationType
{
    OrderConfirmation = 1,
    PaymentConfirmation = 2,
    ShippingUpdate = 3,
    DeliveryConfirmation = 4,
    ReturnConfirmation = 5,
    RefundConfirmation = 6,
    AccountCreated = 7,
    PasswordReset = 8
}
```

**BookstoreAPI.Domain/ValueObjects/Address.cs**
```csharp
namespace BookstoreAPI.Domain.ValueObjects;

public class Address
{
    public string Street { get; private set; }
    public string City { get; private set; }
    public string State { get; private set; }
    public string PostalCode { get; private set; }
    public string Country { get; private set; }

    private Address() { }

    public Address(string street, string city, string state, string postalCode, string country)
    {
        if (string.IsNullOrWhiteSpace(street))
            throw new ArgumentException("Street cannot be empty", nameof(street));
        if (string.IsNullOrWhiteSpace(city))
            throw new ArgumentException("City cannot be empty", nameof(city));
        if (string.IsNullOrWhiteSpace(state))
            throw new ArgumentException("State cannot be empty", nameof(state));
        if (string.IsNullOrWhiteSpace(postalCode))
            throw new ArgumentException("Postal code cannot be empty", nameof(postalCode));
        if (string.IsNullOrWhiteSpace(country))
            throw new ArgumentException("Country cannot be empty", nameof(country));

        Street = street;
        City = city;
        State = state;
        PostalCode = postalCode;
        Country = country;
    }

    public override bool Equals(object? obj)
    {
        if (obj is not Address other) return false;
        return Street == other.Street &&
               City == other.City &&
               State == other.State &&
               PostalCode == other.PostalCode &&
               Country == other.Country;
    }

    public override int GetHashCode()
    {
        return HashCode.Combine(Street, City, State, PostalCode, Country);
    }

    public override string ToString()
    {
        return $"{Street}, {City}, {State} {PostalCode}, {Country}";
    }
}
```

**BookstoreAPI.Domain/ValueObjects/Money.cs**
```csharp
namespace BookstoreAPI.Domain.ValueObjects;

public class Money
{
    public decimal Amount { get; private set; }
    public string Currency { get; private set; }

    private Money() { }

    public Money(decimal amount, string currency = "USD")
    {
        if (amount < 0)
            throw new ArgumentException("Amount cannot be negative", nameof(amount));
        if (string.IsNullOrWhiteSpace(currency))
            throw new ArgumentException("Currency cannot be empty", nameof(currency));

        Amount = Math.Round(amount, 2);
        Currency = currency.ToUpperInvariant();
    }

    public Money Add(Money other)
    {
        if (Currency != other.Currency)
            throw new InvalidOperationException("Cannot add money with different currencies");
        
        return new Money(Amount + other.Amount, Currency);
    }

    public Money Subtract(Money other)
    {
        if (Currency != other.Currency)
            throw new InvalidOperationException("Cannot subtract money with different currencies");
        
        return new Money(Amount - other.Amount, Currency);
    }

    public Money Multiply(decimal multiplier)
    {
        return new Money(Amount * multiplier, Currency);
    }

    public static Money Zero(string currency = "USD")
    {
        return new Money(0, currency);
    }

    public override bool Equals(object? obj)
    {
        if (obj is not Money other) return false;
        return Amount == other.Amount && Currency == other.Currency;
    }

    public override int GetHashCode()
    {
        return HashCode.Combine(Amount, Currency);
    }

    public override string ToString()
    {
        return $"{Amount:C} {Currency}";
    }

    public static bool operator ==(Money left, Money right)
    {
        return left?.Equals(right) ?? right is null;
    }

    public static bool operator !=(Money left, Money right)
    {
        return !(left == right);
    }

    public static bool operator >(Money left, Money right)
    {
        if (left.Currency != right.Currency)
            throw new InvalidOperationException("Cannot compare money with different currencies");
        return left.Amount > right.Amount;
    }

    public static bool operator <(Money left, Money right)
    {
        if (left.Currency != right.Currency)
            throw new InvalidOperationException("Cannot compare money with different currencies");
        return left.Amount < right.Amount;
    }

    public static bool operator >=(Money left, Money right)
    {
        return left > right || left == right;
    }

    public static bool operator <=(Money left, Money right)
    {
        return left < right || left == right;
    }
}
```

**BookstoreAPI.Domain/ValueObjects/Email.cs**
```csharp
using System.Text.RegularExpressions;

namespace BookstoreAPI.Domain.ValueObjects;

public class Email
{
    private static readonly Regex EmailRegex = new Regex(
        @"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$",
        RegexOptions.Compiled | RegexOptions.IgnoreCase);

    public string Value { get; private set; }

    private Email() { }

    public Email(string value)
    {
        if (string.IsNullOrWhiteSpace(value))
            throw new ArgumentException("Email cannot be empty", nameof(value));

        if (!EmailRegex.IsMatch(value))
            throw new ArgumentException("Invalid email format", nameof(value));

        Value = value.ToLowerInvariant();
    }

    public override bool Equals(object? obj)
    {
        if (obj is not Email other) return false;
        return Value == other.Value;
    }

    public override int GetHashCode()
    {
        return Value.GetHashCode();
    }

    public override string ToString()
    {
        return Value;
    }

    public static implicit operator string(Email email)
    {
        return email.Value;
    }

    public static explicit operator Email(string email)
    {
        return new Email(email);
    }
}
```

**BookstoreAPI.Domain/ValueObjects/ISBN.cs**
```csharp
using System.Text.RegularExpressions;

namespace BookstoreAPI.Domain.ValueObjects;

public class ISBN
{
    private static readonly Regex ISBN10Regex = new Regex(@"^\d{9}[\dX]$", RegexOptions.Compiled);
    private static readonly Regex ISBN13Regex = new Regex(@"^\d{13}$", RegexOptions.Compiled);

    public string Value { get; private set; }

    private ISBN() { }

    public ISBN(string value)
    {
        if (string.IsNullOrWhiteSpace(value))
            throw new ArgumentException("ISBN cannot be empty", nameof(value));

        var cleanValue = value.Replace("-", "").Replace(" ", "").ToUpperInvariant();

        if (!IsValidISBN(cleanValue))
            throw new ArgumentException("Invalid ISBN format", nameof(value));

        Value = cleanValue;
    }

    private static bool IsValidISBN(string isbn)
    {
        return ISBN10Regex.IsMatch(isbn) || ISBN13Regex.IsMatch(isbn);
    }

    public override bool Equals(object? obj)
    {
        if (obj is not ISBN other) return false;
        return Value == other.Value;
    }

    public override int GetHashCode()
    {
        return Value.GetHashCode();
    }

    public override string ToString()
    {
        return Value;
    }

    public static implicit operator string(ISBN isbn)
    {
        return isbn.Value;
    }

    public static explicit operator ISBN(string isbn)
    {
        return new ISBN(isbn);
    }
}
```

**BookstoreAPI.Domain/Exceptions/DomainException.cs**
```csharp
namespace BookstoreAPI.Domain.Exceptions;

public abstract class DomainException : Exception
{
    protected DomainException(string message) : base(message)
    {
    }

    protected DomainException(string message, Exception innerException) : base(message, innerException)
    {
    }
}
```

**BookstoreAPI.Domain/Exceptions/NotFoundException.cs**
```csharp
namespace BookstoreAPI.Domain.Exceptions;

public class NotFoundException : DomainException
{
    public NotFoundException(string entityName, object key)
        : base($"{entityName} with key '{key}' was not found.")
    {
    }

    public NotFoundException(string message) : base(message)
    {
    }
}
```

**BookstoreAPI.Domain/Exceptions/ValidationException.cs**
```csharp
namespace BookstoreAPI.Domain.Exceptions;

public class ValidationException : DomainException
{
    public ValidationException(string message) : base(message)
    {
    }

    public ValidationException(string property, string message)
        : base($"Validation failed for '{property}': {message}")
    {
    }
}
```

**BookstoreAPI.Domain/Exceptions/BusinessRuleException.cs**
```csharp
namespace BookstoreAPI.Domain.Exceptions;

public class BusinessRuleException : DomainException
{
    public BusinessRuleException(string message) : base(message)
    {
    }
}
```

**BookstoreAPI.Domain/Exceptions/InsufficientStockException.cs**
```csharp
namespace BookstoreAPI.Domain.Exceptions;

public class InsufficientStockException : BusinessRuleException
{
    public InsufficientStockException(string bookTitle, int requestedQuantity, int availableQuantity)
        : base($"Insufficient stock for '{bookTitle}'. Requested: {requestedQuantity}, Available: {availableQuantity}")
    {
    }
}
```

**BookstoreAPI.Domain/Interfaces/IRepository.cs**
```csharp
using System.Linq.Expressions;
using BookstoreAPI.Domain.Common;

namespace BookstoreAPI.Domain.Interfaces;

public interface IRepository<T> where T : BaseEntity
{
    Task<T?> GetByIdAsync(Guid id, CancellationToken cancellationToken = default);
    Task<IEnumerable<T>> GetAllAsync(CancellationToken cancellationToken = default);
    Task<IEnumerable<T>> FindAsync(Expression<Func<T, bool>> predicate, CancellationToken cancellationToken = default);
    Task<T?> FirstOrDefaultAsync(Expression<Func<T, bool>> predicate, CancellationToken cancellationToken = default);
    Task<bool> AnyAsync(Expression<Func<T, bool>> predicate, CancellationToken cancellationToken = default);
    Task<int> CountAsync(Expression<Func<T, bool>>? predicate = null, CancellationToken cancellationToken = default);
    Task<T> AddAsync(T entity, CancellationToken cancellationToken = default);
    Task<IEnumerable<T>> AddRangeAsync(IEnumerable<T> entities, CancellationToken cancellationToken = default);
    Task UpdateAsync(T entity, CancellationToken cancellationToken = default);
    Task DeleteAsync(T entity, CancellationToken cancellationToken = default);
    Task DeleteAsync(Guid id, CancellationToken cancellationToken = default);
    Task<IEnumerable<T>> GetPagedAsync(int pageNumber, int pageSize, CancellationToken cancellationToken = default);
    Task<IEnumerable<T>> GetPagedAsync(Expression<Func<T, bool>> predicate, int pageNumber, int pageSize, CancellationToken cancellationToken = default);
}
```

**BookstoreAPI.Domain/Entities/User.cs**
```csharp
using BookstoreAPI.Domain.Common;
using BookstoreAPI.Domain.Enums;
using BookstoreAPI.Domain.ValueObjects;

namespace BookstoreAPI.Domain.Entities;

public class User : BaseEntity
{
    public string FirstName { get; private set; } = string.Empty;
    public string LastName { get; private set; } = string.Empty;
    public Email Email { get; private set; } = null!;
    public string PasswordHash { get; private set; } = string.Empty;
    public UserRole Role { get; private set; }
    public bool IsActive { get; private set; }
    public DateTime? LastLoginAt { get; private set; }
    public string? RefreshToken { get; private set; }
    public DateTime? RefreshTokenExpiryTime { get; private set; }

    // Navigation properties
    public virtual ICollection<UserAddress> Addresses { get; private set; } = new List<UserAddress>();
    public virtual ICollection<Order> Orders { get; private set; } = new List<Order>();
    public virtual ShoppingCart? ShoppingCart { get; private set; }
    public virtual ICollection<ReturnRequest> ReturnRequests { get; private set; } = new List<ReturnRequest>();

    private User() { }

    public User(string firstName, string lastName, Email email, string passwordHash, UserRole role = UserRole.Customer)
    {
        FirstName = firstName ?? throw new ArgumentNullException(nameof(firstName));
        LastName = lastName ?? throw new ArgumentNullException(nameof(lastName));
        Email = email ?? throw new ArgumentNullException(nameof(email));
        PasswordHash = passwordHash ?? throw new ArgumentNullException(nameof(passwordHash));
        Role = role;
        IsActive = true;
    }

    public void UpdateProfile(string firstName, string lastName)
    {
        FirstName = firstName ?? throw new ArgumentNullException(nameof(firstName));
        LastName = lastName ?? throw new ArgumentNullException(nameof(lastName));
        UpdateTimestamp(Email.Value);
    }

    public void UpdatePassword(string passwordHash)
    {
        PasswordHash = passwordHash ?? throw new ArgumentNullException(nameof(passwordHash));
        UpdateTimestamp(Email.Value);
    }

    public void UpdateLastLogin()
    {
        LastLoginAt = DateTime.UtcNow;
        UpdateTimestamp(Email.Value);
    }

    public void SetRefreshToken(string refreshToken, DateTime expiryTime)
    {
        RefreshToken = refreshToken;
        RefreshTokenExpiryTime = expiryTime;
        UpdateTimestamp(Email.Value);
    }

    public void ClearRefreshToken()
    {
        RefreshToken = null;
        RefreshTokenExpiryTime = null;
        UpdateTimestamp(Email.Value);
    }

    public void Deactivate()
    {
        IsActive = false;
        UpdateTimestamp(Email.Value);
    }

    public void Activate()
    {
        IsActive = true;
        UpdateTimestamp(Email.Value);
    }

    public void ChangeRole(UserRole newRole)
    {
        Role = newRole;
        UpdateTimestamp(Email.Value);
    }

    public string FullName => $"{FirstName} {LastName}";
}
```

**BookstoreAPI.Domain/Entities/UserAddress.cs**
```csharp
using BookstoreAPI.Domain.Common;
using BookstoreAPI.Domain.ValueObjects;

namespace BookstoreAPI.Domain.Entities;

public class UserAddress : BaseEntity
{
    public Guid UserId { get; private set; }
    public string Label { get; private set; } = string.Empty;
    public Address Address { get; private set; } = null!;
    public bool IsDefault { get; private set; }

    // Navigation properties
    public virtual User User { get; private set; } = null!;

    private UserAddress() { }

    public UserAddress(Guid userId, string label, Address address, bool isDefault = false)
    {
        UserId = userId;
        Label = label ?? throw new ArgumentNullException(nameof(label));
        Address = address ?? throw new ArgumentNullException(nameof(address));
        IsDefault = isDefault;
    }

    public void UpdateAddress(Address address)
    {
        Address = address ?? throw new ArgumentNullException(nameof(address));
        UpdateTimestamp(string.Empty);
    }

    public void UpdateLabel(string label)
    {
        Label = label ?? throw new ArgumentNullException(nameof(label));
        UpdateTimestamp(string.Empty);
    }

    public void SetAsDefault()
    {
        IsDefault = true;
        UpdateTimestamp(string.Empty);
    }

    public void UnsetAsDefault()
    {
        IsDefault = false;
        UpdateTimestamp(string.Empty);
    }
}
```

**BookstoreAPI.Domain/Entities/Category.cs**
```csharp
using BookstoreAPI.Domain.Common;

namespace BookstoreAPI.Domain.Entities;

public class Category : BaseEntity
{
    public string Name { get; private set; } = string.Empty;
    public string Description { get; private set; } = string.Empty;
    public bool IsActive { get; private set; }

    // Navigation properties
    public virtual ICollection<Book> Books { get; private set; } = new List<Book>();

    private Category() { }

    public Category(string name, string description)
    {
        Name = name ?? throw new ArgumentNullException(nameof(name));
        Description = description ?? throw new ArgumentNullException(nameof(description));
        IsActive = true;
    }

    public void UpdateDetails(string name, string description)
    {
        Name = name ?? throw new ArgumentNullException(nameof(name));
        Description = description ?? throw new ArgumentNullException(nameof(description));
        UpdateTimestamp(string.Empty);
    }

    public void Activate()
    {
        IsActive = true;
        UpdateTimestamp(string.Empty);
    }

    public void Deactivate()
    {
        IsActive = false;
        UpdateTimestamp(string.Empty);
    }
}
```

**BookstoreAPI.Domain/Entities/Author.cs**
```csharp
using BookstoreAPI.Domain.Common;

namespace BookstoreAPI.Domain.Entities;

public class Author : BaseEntity
{
    public string FirstName { get; private set; } = string.Empty;
    public string LastName { get; private set; } = string.Empty;
    public string Biography { get; private set; } = string.Empty;
    public DateTime? BirthDate { get; private set; }
    public DateTime? DeathDate { get; private set; }

    // Navigation properties
    public virtual ICollection<BookAuthor> BookAuthors { get; private set; } = new List<BookAuthor>();

    private Author() { }

    public Author(string firstName, string lastName, string biography, DateTime? birthDate = null, DateTime? deathDate = null)
    {
        FirstName = firstName ?? throw new ArgumentNullException(nameof(firstName));
        LastName = lastName ?? throw new ArgumentNullException(nameof(lastName));
        Biography = biography ?? throw new ArgumentNullException(nameof(biography));
        BirthDate = birthDate;
        DeathDate = deathDate;
    }

    public void UpdateDetails(string firstName, string lastName, string biography, DateTime? birthDate = null, DateTime? deathDate = null)
    {
        FirstName = firstName ?? throw new ArgumentNullException(nameof(firstName));
        LastName = lastName ?? throw new ArgumentNullException(nameof(lastName));
        Biography = biography ?? throw new ArgumentNullException(nameof(biography));
        BirthDate = birthDate;
        DeathDate = deathDate;
        UpdateTimestamp(string.Empty);
    }

    public string FullName => $"{FirstName} {LastName}";
}
```

**BookstoreAPI.Domain/Entities/Publisher.cs**
```csharp
using BookstoreAPI.Domain.Common;
using BookstoreAPI.Domain.ValueObjects;

namespace BookstoreAPI.Domain.Entities;

public class Publisher : BaseEntity
{
    public string Name { get; private set; } = string.Empty;
    public string Description { get; private set; } = string.Empty;
    public Address? Address { get; private set; }
    public string? Website { get; private set; }
    public string? ContactEmail { get; private set; }

    // Navigation properties
    public virtual ICollection<Book> Books { get; private set; } = new List<Book>();

    private Publisher() { }

    public Publisher(string name, string description, Address? address = null, string? website = null, string? contactEmail = null)
    {
        Name = name ?? throw new ArgumentNullException(nameof(name));
        Description = description ?? throw new ArgumentNullException(nameof(description));
        Address = address;
        Website = website;
        ContactEmail = contactEmail;
    }

    public void UpdateDetails(string name, string description, Address? address = null, string? website = null, string? contactEmail = null)
    {
        Name = name ?? throw new ArgumentNullException(nameof(name));
        Description = description ?? throw new ArgumentNullException(nameof(description));
        Address = address;
        Website = website;
        ContactEmail = contactEmail;
        UpdateTimestamp(string.Empty);
    }
}
```

**BookstoreAPI.Domain/Entities/Book.cs**
```csharp
using BookstoreAPI.Domain.Common;
using BookstoreAPI.Domain.ValueObjects;

namespace BookstoreAPI.Domain.Entities;

public class Book : BaseEntity
{
    public string Title { get; private set; } = string.Empty;
    public string Description { get; private set; } = string.Empty;
    public ISBN ISBN { get; private set; } = null!;
    public Money Price { get; private set; } = null!;
    public DateTime PublicationDate { get; private set; }
    public int PageCount { get; private set; }
    public string Language { get; private set; } = string.Empty;
    public string? ImageUrl { get; private set; }
    public bool IsActive { get; private set; }
    public Guid CategoryId { get; private set; }
    public Guid PublisherId { get; private set; }

    // Navigation properties
    public virtual Category Category { get; private set; } = null!;
    public virtual Publisher Publisher { get; private set; } = null!;
    public virtual ICollection<BookAuthor> BookAuthors { get; private set; } = new List<BookAuthor>();
    public virtual Inventory? Inventory { get; private set; }
    public virtual ICollection<OrderItem> OrderItems { get; private set; } = new List<OrderItem>();
    public virtual ICollection<CartItem> CartItems { get; private set; } = new List<CartItem>();

    private Book() { }

    public Book(string title, string description, ISBN isbn, Money price, DateTime publicationDate, 
               int pageCount, string language, Guid categoryId, Guid publisherId, string? imageUrl = null)
    {
        Title = title ?? throw new ArgumentNullException(nameof(title));
        Description = description ?? throw new ArgumentNullException(nameof(description));
        ISBN = isbn ?? throw new ArgumentNullException(nameof(isbn));
        Price = price ?? throw new ArgumentNullException(nameof(price));
        PublicationDate = publicationDate;
        PageCount = pageCount > 0 ? pageCount : throw new ArgumentException("Page count must be positive", nameof(pageCount));
        Language = language ?? throw new ArgumentNullException(nameof(language));
        CategoryId = categoryId;
        PublisherId = publisherId;
        ImageUrl = imageUrl;
        IsActive = true;
    }

    public void UpdateDetails(string title, string description, Money price, int pageCount, 
                             string language, Guid categoryId, string? imageUrl = null)
    {
        Title = title ?? throw new ArgumentNullException(nameof(title));
        Description = description ?? throw new ArgumentNullException(nameof(description));
        Price = price ?? throw new ArgumentNullException(nameof(price));
        PageCount = pageCount > 0 ? pageCount : throw new ArgumentException("Page count must be positive", nameof(pageCount));
        Language = language ?? throw new ArgumentNullException(nameof(language));
        CategoryId = categoryId;
        ImageUrl = imageUrl;
        UpdateTimestamp(string.Empty);
    }

    public void UpdatePrice(Money newPrice)
    {
        Price = newPrice ?? throw new ArgumentNullException(nameof(newPrice));
        UpdateTimestamp(string.Empty);
    }

    public void Activate()
    {
        IsActive = true;
        UpdateTimestamp(string.Empty);
    }

    public void Deactivate()
    {
        IsActive = false;
        UpdateTimestamp(string.Empty);
    }
}
```

**BookstoreAPI.Domain/Entities/BookAuthor.cs**
```csharp
using BookstoreAPI.Domain.Common;

namespace BookstoreAPI.Domain.Entities;

public class BookAuthor : BaseEntity
{
    public Guid BookId { get; private set; }
    public Guid AuthorId { get; private set; }
    public int Order { get; private set; }

    // Navigation properties
    public virtual Book Book { get; private set; } = null!;
    public virtual Author Author { get; private set; } = null!;

    private BookAuthor() { }

    public BookAuthor(Guid bookId, Guid authorId, int order = 1)
    {
        BookId = bookId;
        AuthorId = authorId;
        Order = order > 0 ? order : throw new ArgumentException("Order must be positive", nameof(order));
    }

    public void UpdateOrder(int order)
    {
        Order = order > 0 ? order : throw new ArgumentException("Order must be positive", nameof(order));
        UpdateTimestamp(string.Empty);
    }
}
```

**BookstoreAPI.Domain/Entities/Inventory.cs**
```csharp
using BookstoreAPI.Domain.Common;
using BookstoreAPI.Domain.Exceptions;

namespace BookstoreAPI.Domain.Entities;

public class Inventory : BaseEntity
{
    public Guid BookId { get; private set; }
    public int StockQuantity { get; private set; }
    public int ReservedQuantity { get; private set; }
    public int ReorderLevel { get; private set; }
    public int MaxStockLevel { get; private set; }

    // Navigation properties
    public virtual Book Book { get; private set; } = null!;

    private Inventory() { }

    public Inventory(Guid bookId, int stockQuantity, int reorderLevel, int maxStockLevel)
    {
        BookId = bookId;
        StockQuantity = stockQuantity >= 0 ? stockQuantity : throw new ArgumentException("Stock quantity cannot be negative", nameof(stockQuantity));
        ReservedQuantity = 0;
        ReorderLevel = reorderLevel >= 0 ? reorderLevel : throw new ArgumentException("Reorder level cannot be negative", nameof(reorderLevel));
        MaxStockLevel = maxStockLevel > 0 ? maxStockLevel : throw new ArgumentException("Max stock level must be positive", nameof(maxStockLevel));
    }

    public int AvailableQuantity => StockQuantity - ReservedQuantity;

    public bool IsInStock => AvailableQuantity > 0;

    public bool NeedsReorder => StockQuantity <= ReorderLevel;

    public void AddStock(int quantity)
    {
        if (quantity <= 0)
            throw new ArgumentException("Quantity must be positive", nameof(quantity));

        var newQuantity = StockQuantity + quantity;
        if (newQuantity > MaxStockLevel)
            throw new BusinessRuleException($"Adding {quantity} units would exceed maximum stock level of {MaxStockLevel}");

        StockQuantity = newQuantity;
        UpdateTimestamp(string.Empty);
    }

    public void RemoveStock(int quantity)
    {
        if (quantity <= 0)
            throw new ArgumentException("Quantity must be positive", nameof(quantity));

        if (quantity > AvailableQuantity)
            throw new InsufficientStockException(Book?.Title ?? "Unknown", quantity, AvailableQuantity);

        StockQuantity -= quantity;
        UpdateTimestamp(string.Empty);
    }

    public void ReserveStock(int quantity)
    {
        if (quantity <= 0)
            throw new ArgumentException("Quantity must be positive", nameof(quantity));

        if (quantity > AvailableQuantity)
            throw new InsufficientStockException(Book?.Title ?? "Unknown", quantity, 