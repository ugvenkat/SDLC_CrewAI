using BookstoreAPI.Application.Features.Orders.Commands.CancelOrder;
using BookstoreAPI.Application.Features.Orders.Commands.CreateOrder;
using BookstoreAPI.Application.Features.Orders.Commands.ProcessRefund;
using BookstoreAPI.Application.Features.Orders.Commands.UpdateOrderStatus;
using BookstoreAPI.Application.Features.Orders.Queries.GetOrderById;
using BookstoreAPI.Application.Features.Orders.Queries.GetOrders;
using BookstoreAPI.Application.Features.Orders.Queries.GetUserOrders;
using MediatR;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace BookstoreAPI.API.Controllers;

[ApiController]
[Route("api/[controller]")]
[Authorize]
public class OrdersController : ControllerBase
{
    private readonly IMediator _mediator;

    public OrdersController(IMediator mediator)
    {
        _mediator = mediator;
    }

    [HttpGet]
    [Authorize(Policy = "AdminOnly")]
    public async Task<IActionResult> GetOrders([FromQuery] GetOrdersQuery query)
    {
        var result = await _mediator.Send(query);
        return Ok(result);
    }

    [HttpGet("my-orders")]
    public async Task<IActionResult> GetMyOrders([FromQuery] GetUserOrdersQuery query)
    {
        query.UserId = GetCurrentUserId();
        var result = await _mediator.Send(query);
        return Ok(result);
    }

    [HttpGet("{id}")]
    public async Task<IActionResult> GetOrder(Guid id)
    {
        var query = new GetOrderByIdQuery { Id = id };
        var result = await _mediator.Send(query);
        
        // Check if user owns this order or is admin
        var currentUserId = GetCurrentUserId();
        var isAdmin = User.IsInRole("Admin");
        
        if (result.UserId != currentUserId && !isAdmin)
        {
            return Forbid();
        }
        
        return Ok(result);
    }

    [HttpPost]
    public async Task<IActionResult> CreateOrder([FromBody] CreateOrderCommand command)
    {
        command.UserId = GetCurrentUserId();
        var result = await _mediator.Send(command);
        return CreatedAtAction(nameof(GetOrder), new { id = result.Id }, result);
    }

    [HttpPost("{id}/cancel")]
    public async Task<IActionResult> CancelOrder(Guid id)
    {
        var command = new CancelOrderCommand 
        { 
            Id = id, 
            UserId = GetCurrentUserId() 
        };
        
        await _mediator.Send(command);
        return Ok(new { message = "Order cancelled successfully" });
    }

    [HttpPost("{id}/refund")]
    public async Task<IActionResult> ProcessRefund(Guid id, [FromBody] ProcessRefundRequest request)
    {
        var command = new ProcessRefundCommand
        {
            OrderId = id,
            UserId = GetCurrentUserId(),
            Reason = request.Reason,
            RefundAmount = request.RefundAmount
        };
        
        var result = await _mediator.Send(command);
        return Ok(result);
    }

    [HttpPut("{id}/status")]
    [Authorize(Policy = "AdminOnly")]
    public async Task<IActionResult> UpdateOrderStatus(Guid id, [FromBody] UpdateOrderStatusRequest request)
    {
        var command = new UpdateOrderStatusCommand
        {
            OrderId = id,
            Status = request.Status,
            TrackingNumber = request.TrackingNumber,
            Notes = request.Notes
        };
        
        var result = await _mediator.Send(command);
        return Ok(result);
    }

    [HttpGet("{id}/tracking")]
    public async Task<IActionResult> GetOrderTracking(Guid id)
    {
        var query = new GetOrderByIdQuery { Id = id };
        var result = await _mediator.Send(query);
        
        // Check if user owns this order or is admin
        var currentUserId = GetCurrentUserId();
        var isAdmin = User.IsInRole("Admin");
        
        if (result.UserId != currentUserId && !isAdmin)
        {
            return Forbid();
        }
        
        return Ok(new
        {
            orderId = result.Id,
            status = result.Status,
            trackingNumber = result.TrackingNumber,
            estimatedDelivery = result.EstimatedDeliveryDate,
            shippingAddress = result.ShippingAddress
        });
    }

    [HttpPost("{id}/return")]
    public async Task<IActionResult> RequestReturn(Guid id, [FromBody] ReturnRequestRequest request)
    {
        // This would typically be a separate command
        var command = new ProcessRefundCommand
        {
            OrderId = id,
            UserId = GetCurrentUserId(),
            Reason = request.Reason,
            RefundAmount = null // Will be calculated
        };
        
        var result = await _mediator.Send(command);
        return Ok(result);
    }

    private Guid GetCurrentUserId()
    {
        var userId = User.FindFirst("userId")?.Value;
        if (string.IsNullOrEmpty(userId))
        {
            throw new UnauthorizedAccessException("User ID not found in token");
        }
        return Guid.Parse(userId);
    }
}

public class ProcessRefundRequest
{
    public string Reason { get; set; } = string.Empty;
    public decimal? RefundAmount { get; set; }
}

public class UpdateOrderStatusRequest
{
    public string Status { get; set; } = string.Empty;
    public string? TrackingNumber { get; set; }
    public string? Notes { get; set; }
}

public class ReturnRequestRequest
{
    public string Reason { get; set; } = string.Empty;
    public List<Guid>? ItemIds { get; set; }
}