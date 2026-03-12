using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Application.DTOs.Orders;

public class CreateOrderDto
{
    [Required]
    public Guid ShippingAddressId { get; set; }

    [Required]
    public Guid BillingAddressId { get; set; }

    [Required]
    public string PaymentMethod { get; set; } = string.Empty;

    [Required]
    public PaymentDetailsDto PaymentDetails { get; set; } = null!;

    public string? Notes { get; set; }
}