using BookstoreAPI.Application.Features.Books.Commands.CreateBook;
using BookstoreAPI.Application.Features.Books.Commands.DeleteBook;
using BookstoreAPI.Application.Features.Books.Commands.UpdateBook;
using BookstoreAPI.Application.Features.Books.Queries.GetBookById;
using BookstoreAPI.Application.Features.Books.Queries.GetBooks;
using BookstoreAPI.Application.Features.Books.Queries.SearchBooks;
using MediatR;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace BookstoreAPI.API.Controllers;

[ApiController]
[Route("api/[controller]")]
public class BooksController : ControllerBase
{
    private readonly IMediator _mediator;

    public BooksController(IMediator mediator)
    {
        _mediator = mediator;
    }

    [HttpGet]
    public async Task<IActionResult> GetBooks([FromQuery] GetBooksQuery query)
    {
        var result = await _mediator.Send(query);
        return Ok(result);
    }

    [HttpGet("{id}")]
    public async Task<IActionResult> GetBook(Guid id)
    {
        var query = new GetBookByIdQuery { Id = id };
        var result = await _mediator.Send(query);
        return Ok(result);
    }

    [HttpGet("search")]
    public async Task<IActionResult> SearchBooks([FromQuery] SearchBooksQuery query)
    {
        var result = await _mediator.Send(query);
        return Ok(result);
    }

    [HttpPost]
    [Authorize(Policy = "AdminOnly")]
    public async Task<IActionResult> CreateBook([FromBody] CreateBookCommand command)
    {
        var result = await _mediator.Send(command);
        return CreatedAtAction(nameof(GetBook), new { id = result.Id }, result);
    }

    [HttpPut("{id}")]
    [Authorize(Policy = "AdminOnly")]
    public async Task<IActionResult> UpdateBook(Guid id, [FromBody] UpdateBookCommand command)
    {
        if (id != command.Id)
        {
            return BadRequest("ID mismatch");
        }

        var result = await _mediator.Send(command);
        return Ok(result);
    }

    [HttpDelete("{id}")]
    [Authorize(Policy = "AdminOnly")]
    public async Task<IActionResult> DeleteBook(Guid id)
    {
        var command = new DeleteBookCommand { Id = id };
        await _mediator.Send(command);
        return NoContent();
    }

    [HttpPost("{id}/stock")]
    [Authorize(Policy = "AdminOnly")]
    public async Task<IActionResult> UpdateStock(Guid id, [FromBody] UpdateStockRequest request)
    {
        var command = new UpdateBookCommand 
        { 
            Id = id, 
            StockQuantity = request.Quantity 
        };
        
        var result = await _mediator.Send(command);
        return Ok(result);
    }

    [HttpGet("categories")]
    public async Task<IActionResult> GetCategories()
    {
        // This would typically come from a separate query
        var categories = new[]
        {
            "Fiction", "Non-Fiction", "Science Fiction", "Fantasy", "Mystery",
            "Romance", "Thriller", "Biography", "History", "Science", "Technology",
            "Business", "Self-Help", "Health", "Travel", "Cooking", "Art", "Religion"
        };
        
        return Ok(categories);
    }

    [HttpGet("authors")]
    public async Task<IActionResult> GetAuthors([FromQuery] string? search = null)
    {
        // This would typically come from a separate query to get distinct authors
        var query = new SearchBooksQuery 
        { 
            Author = search,
            PageSize = 100 
        };
        
        var result = await _mediator.Send(query);
        var authors = result.Items
            .Select(b => b.Author)
            .Distinct()
            .OrderBy(a => a)
            .ToList();
            
        return Ok(authors);
    }

    [HttpGet("publishers")]
    public async Task<IActionResult> GetPublishers([FromQuery] string? search = null)
    {
        // This would typically come from a separate query to get distinct publishers
        var query = new SearchBooksQuery 
        { 
            Publisher = search,
            PageSize = 100 
        };
        
        var result = await _mediator.Send(query);
        var publishers = result.Items
            .Select(b => b.Publisher)
            .Distinct()
            .OrderBy(p => p)
            .ToList();
            
        return Ok(publishers);
    }
}

public class UpdateStockRequest
{
    public int Quantity { get; set; }
}