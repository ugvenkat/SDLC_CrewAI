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