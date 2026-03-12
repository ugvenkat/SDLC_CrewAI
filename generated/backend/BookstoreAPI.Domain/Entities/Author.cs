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