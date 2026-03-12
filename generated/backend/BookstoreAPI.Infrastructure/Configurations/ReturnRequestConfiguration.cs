using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using BookstoreAPI.Domain.Entities;

namespace BookstoreAPI.Infrastructure.Configurations;

public class ReturnRequestConfiguration : IEntityTypeConfiguration<ReturnRequest>
{
    public void Configure(EntityTypeBuilder<ReturnRequest> builder)
    {
        builder.HasKey(rr => rr.Id);

        builder.Property(rr => rr.Reason)
            .IsRequired()
            .HasMaxLength(1000);

        builder.Property(rr => rr.Status)
            .IsRequired()
            .HasMaxLength(50);

        builder.Property(rr => rr.RefundAmount)
            .HasColumnType("decimal(18,2)");

        builder.Property(rr => rr.CreatedAt)
            .IsRequired();

        builder.Property(rr => rr.UpdatedAt)
            .IsRequired();

        builder.HasOne(rr => rr.Order)
            .WithMany(o => o.ReturnRequests)
            .HasForeignKey(rr => rr.OrderId)
            .OnDelete(DeleteBehavior.Restrict);

        builder.HasOne(rr => rr.OrderItem)
            .WithMany()
            .HasForeignKey(rr => rr.OrderItemId)
            .OnDelete(DeleteBehavior.Restrict);
    }
}