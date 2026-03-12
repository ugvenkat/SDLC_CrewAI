using BookstoreAPI.Application.Features.Cart.Commands.AddToCart;
using BookstoreAPI.Application.Features.Cart.Commands.ClearCart;
using BookstoreAPI.Application.Features.Cart.Commands.RemoveFromCart;
using BookstoreAPI.Application.Features.Cart.Commands.UpdateCartItem;
using BookstoreAPI.Application.Features.Cart.Queries.GetCart;
using MediatR;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace BookstoreAPI.API.Controllers;

[ApiController]
[Route("api/[controller]")]
[Authorize]
public class CartController : ControllerBase
{
    private readonly IMediator _mediator;

    public CartController(IMediator mediator)
    {
        _mediator = mediator;
    }

    [HttpGet]
    public async Task<IActionResult> GetCart()
    {
        var userId = GetCurrentUserId();
        var query = new GetCartQuery { UserId = userId };
        var result = await _mediator.Send(query);
        return Ok(result);
    }

    [HttpPost("items")]
    public async Task<IActionResult> AddToCart([FromBody] AddToCartCommand command)
    {
        command.UserId = GetCurrentUserId();
        var result = await _mediator.Send(command);
        return Ok(result);
    }

    [HttpPut("items/{bookId}")]
    public async Task<IActionResult> UpdateCartItem(Guid bookId, [FromBody] UpdateCartItemRequest request)
    {
        var command = new UpdateCartItemCommand
        {
            UserId = GetCurrentUserId(),
            BookId = bookId,
            Quantity = request.Quantity
        };
        
        var result = await _mediator.Send(command);
        return Ok(result);
    }

    [HttpDelete("items/{bookId}")]
    public async Task<IActionResult> RemoveFromCart(Guid bookId)
    {
        var command = new RemoveFromCartCommand
        {
            UserId = GetCurrentUserId(),
            BookId = bookId
        };
        
        await _mediator.Send(command);
        return NoContent();
    }

    [HttpDelete]
    public async Task<IActionResult> ClearCart()
    {
        var command = new ClearCartCommand { UserId = GetCurrentUserId() };
        await _mediator.Send(command);
        return NoContent();
    }

    [HttpGet("count")]
    public async Task<IActionResult> GetCartItemCount()
    {
        var userId = GetCurrentUserId();
        var query = new GetCartQuery { UserId = userId };
        var result = await _mediator.Send(query);
        
        var totalItems = result.Items.Sum(i => i.Quantity);
        return Ok(new { count = totalItems });
    }

    [HttpGet("total")]
    public async Task<IActionResult> GetCartTotal()
    {
        var userId = GetCurrentUserId();
        var query = new GetCartQuery { UserId = userId };
        var result = await _mediator.Send(query);
        
        return Ok(new 
        { 
            subtotal = result.Subtotal,
            tax = result.Tax,
            total = result.Total
        });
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

public class UpdateCartItemRequest
{
    public int Quantity { get; set; }
}