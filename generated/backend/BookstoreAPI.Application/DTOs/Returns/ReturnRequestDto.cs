using BookstoreAPI.Application.DTOs.Orders;

namespace BookstoreAPI.Application.DTOs.Returns;

public class ReturnRequestDto
{
    public Guid Id { get; set; }
    public string RequestNumber { get; set; } = string.Empty;
    public Guid OrderId { get; set; }
    public OrderDto Order { get; set; } = null!;
    public List<ReturnItemDto> Items { get; set; } = new();
    public string Reason { get; set; } = string.Empty;
    public string Description { get; set; } = string.Empty;
    public string Status { get; set; } = string.Empty;
    public decimal RefundAmount { get; set; }
    public DateTime RequestDate { get; set; }
    public DateTime? ProcessedDate { get; set; }
    public string? AdminNotes { get; set; }
}