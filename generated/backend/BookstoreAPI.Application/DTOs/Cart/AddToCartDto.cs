using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Application.DTOs.Cart;

public class AddToCartDto
{
    [Required]
    public Guid BookId { get; set; }

    [Required]
    [Range(1, int.MaxValue)]
    public int Quantity { get; set; }
}