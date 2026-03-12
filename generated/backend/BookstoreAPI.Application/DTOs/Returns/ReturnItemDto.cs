using BookstoreAPI.Application.DTOs.Books;

namespace BookstoreAPI.Application.DTOs.Returns;

public class ReturnItemDto
{
    public Guid Id { get; set; }
    public Guid BookId { get; set; }
    public BookDto Book { get; set; } = null!;
    public int Quantity { get; set; }
    public decimal UnitPrice { get; set; }
    public decimal RefundAmount { get; set; }
    public string Condition { get; set; } = string.Empty;
}