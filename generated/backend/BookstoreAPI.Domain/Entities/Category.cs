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