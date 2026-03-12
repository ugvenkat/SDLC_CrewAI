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