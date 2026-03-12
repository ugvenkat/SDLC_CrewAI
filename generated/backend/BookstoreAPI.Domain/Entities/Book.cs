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