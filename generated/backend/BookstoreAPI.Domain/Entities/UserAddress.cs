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