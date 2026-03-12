using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Application.DTOs.Orders;

public class UpdateOrderStatusDto
{
    [Required]
    public string Status { get; set; } = string.Empty;

    public string? TrackingNumber { get; set; }
    public string? Notes { get; set; }
}