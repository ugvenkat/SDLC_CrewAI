using System.ComponentModel.DataAnnotations;

namespace BookstoreAPI.Application.DTOs.Books;

public class UpdateBookDto
{
    [MaxLength(200)]
    public string? Title { get; set; }

    [MaxLength(100)]
    public string? Author { get; set; }

    [MaxLength(20)]
    public string? ISBN { get; set; }

    [MaxLength(100)]
    public string? Publisher { get; set; }

    public DateTime? PublicationDate { get; set; }

    [MaxLength(1000)]
    public string? Description { get; set; }

    [Range(0.01, double.MaxValue)]
    public decimal? Price { get; set; }

    [MaxLength(50)]
    public string? Category { get; set; }

    public string? ImageUrl { get; set; }

    [Range(0, int.MaxValue)]
    public int? StockQuantity { get; set; }

    public bool? IsActive { get; set; }
}