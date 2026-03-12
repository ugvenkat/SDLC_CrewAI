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