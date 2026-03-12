using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Application.DTOs.Returns;

public class CreateReturnItemDto
{
    [Required]
    public Guid BookId { get; set; }

    [Required]
    [Range(1, int.MaxValue)]
    public int Quantity { get; set; }

    [Required]
    [MaxLength(50)]
    public string Condition { get; set; } = string.Empty;
}