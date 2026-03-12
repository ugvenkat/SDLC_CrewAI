using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Application.DTOs.Orders;

public class PaymentDetailsDto
{
    [Required]
    [CreditCard]
    public string CardNumber { get; set; } = string.Empty;

    [Required]
    public string CardHolderName { get; set; } = string.Empty;

    [Required]
    [RegularExpression(@"^(0[1-9]|1[0-2])\/\d{2}$")]
    public string ExpiryDate { get; set; } = string.Empty;

    [Required]
    [RegularExpression(@"^\d{3,4}$")]
    public string CVV { get; set; } = string.Empty;
}