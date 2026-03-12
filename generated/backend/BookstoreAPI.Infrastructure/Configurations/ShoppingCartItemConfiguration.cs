using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using BookstoreAPI.Domain.Entities;

namespace BookstoreAPI.Infrastructure.Configurations;

public class ShoppingCartItemConfiguration : IEntityTypeConfiguration<ShoppingCartItem>
{
    public void Configure(EntityTypeBuilder<ShoppingCartItem> builder)
    {
        builder.HasKey(sci => sci.Id);

        builder.Property(sci => sci.Quantity)
            .IsRequired();

        builder.Property(sci => sci.AddedAt)
            .IsRequired();

        builder.HasOne(sci => sci.ShoppingCart)
            .WithMany(sc => sc.Items)
            .HasForeignKey(sci => sci.ShoppingCartId)
            .OnDelete(DeleteBehavior.Cascade);

        builder.HasOne(sci => sci.Book)
            .WithMany()
            .HasForeignKey(sci => sci.BookId)
            .OnDelete(DeleteBehavior.Restrict);

        builder.HasIndex(sci => new { sci.ShoppingCartId, sci.BookId })
            .IsUnique();
    }
}