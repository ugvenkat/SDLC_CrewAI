using BookstoreAPI.Application.DTOs.Books;

namespace BookstoreAPI.Application.DTOs.Orders;

public class OrderItemDto
{
    public Guid Id { get; set; }
    public Guid BookId { get; set; }
    public BookDto Book { get; set; } = null!;
    public int Quantity { get; set; }
    public decimal UnitPrice { get; set; }
    public decimal TotalPrice { get; set; }
}