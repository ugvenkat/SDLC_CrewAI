using BookstoreAPI.Application.DTOs.Books;

namespace BookstoreAPI.Application.DTOs.Cart;

public class CartItemDto
{
    public Guid Id { get; set; }
    public Guid BookId { get; set; }
    public BookDto Book { get; set; } = null!;
    public int Quantity { get; set; }
    public decimal UnitPrice { get; set; }
    public decimal TotalPrice { get; set; }
    public DateTime AddedAt { get; set; }
}