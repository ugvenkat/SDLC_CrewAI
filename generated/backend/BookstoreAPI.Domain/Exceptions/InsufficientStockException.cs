namespace BookstoreAPI.Domain.Exceptions;

public class InsufficientStockException : BusinessRuleException
{
    public InsufficientStockException(string bookTitle, int requestedQuantity, int availableQuantity)
        : base($"Insufficient stock for '{bookTitle}'. Requested: {requestedQuantity}, Available: {availableQuantity}")
    {
    }
}