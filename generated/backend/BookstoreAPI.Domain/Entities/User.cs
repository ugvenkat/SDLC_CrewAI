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