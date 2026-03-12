using Microsoft.Extensions.Logging;
using Moq;
using Xunit;
using BookStore.Services;
using BookStore.Models;
using BookStore.Repositories;
using BookStore.DTOs;
using System.Threading.Tasks;
using System.Collections.Generic;
using System.Linq;

namespace BookStore.Tests.Services
{
    public class BookServiceTests
    {
        private readonly Mock<IBookRepository> _mockBookRepository;
        private readonly Mock<ILogger<BookService>> _mockLogger;
        private readonly BookService _bookService;

        public BookServiceTests()
        {
            _mockBookRepository = new Mock<IBookRepository>();
            _mockLogger = new Mock<ILogger<BookService>>();
            _bookService = new BookService(_mockBookRepository.Object, _mockLogger.Object);
        }

        [Fact]
        public async Task SearchBooksAsync_ByTitle_ReturnsMatchingBooks()
        {
            // Arrange
            var searchCriteria = new BookSearchCriteria { Title = "Great" };
            var books = new List<Book>
            {
                new Book { Id = 1, Title = "The Great Gatsby", Author = "F. Scott Fitzgerald", Price = 12.99m },
                new Book { Id = 2, Title = "Great Expectations", Author = "Charles Dickens", Price = 14.99m }
            };

            _mockBookRepository.Setup(x => x.SearchAsync(It.IsAny<BookSearchCriteria>()))
                .ReturnsAsync(books);

            // Act
            var result = await _bookService.SearchBooksAsync(searchCriteria);

            // Assert
            Assert.True(result.Success);
            Assert.Equal(2, result.Data.Count());
            Assert.All(result.Data, book => Assert.Contains("Great", book.Title));
        }

        [Fact]
        public async Task SearchBooksAsync_ByAuthor_ReturnsMatchingBooks()
        {
            // Arrange
            var searchCriteria = new BookSearchCriteria { Author = "Orwell" };
            var books = new List<Book>
            {
                new Book { Id = 1, Title = "1984", Author = "George Orwell", Price = 13.99m },
                new Book { Id = 2, Title = "Animal Farm", Author = "George Orwell", Price = 11.99m }
            };

            _mockBookRepository.Setup(x => x.SearchAsync(It.IsAny<BookSearchCriteria>()))
                .ReturnsAsync(books);

            // Act
            var result = await _bookService.SearchBooksAsync(searchCriteria);

            // Assert
            Assert.True(result.Success);
            Assert.Equal(2, result.Data.Count());
            Assert.All(result.Data, book => Assert.Contains("Orwell", book.Author));
        }

        [Fact]
        public async Task SearchBooksAsync_ByISBN_ReturnsExactMatch()
        {
            // Arrange
            var isbn = "9780451524935";
            var searchCriteria = new BookSearchCriteria { ISBN = isbn };
            var books = new List<Book>
            {
                new Book { Id = 1, Title = "1984", Author = "George Orwell", ISBN = isbn, Price = 13.99m }
            };

            _mockBookRepository.Setup(x => x.SearchAsync(It.IsAny<BookSearchCriteria>()))
                .ReturnsAsync(books);

            // Act
            var result = await _bookService.SearchBooksAsync(searchCriteria);

            // Assert
            Assert.True(result.Success);
            Assert.Single(result.Data);
            Assert.Equal(isbn, result.Data.First().ISBN);
        }

        [Fact]
        public async Task GetBookByIdAsync_ExistingBook_ReturnsBook()
        {
            // Arrange
            var bookId = 1;
            var book = new Book 
            { 
                Id = bookId, 
                Title = "1984", 
                Author = "George Orwell", 
                Price = 13.99m,
                StockQuantity = 10
            };

            _mockBookRepository.Setup(x => x.GetByIdAsync(bookId))
                .ReturnsAsync(book);

            // Act
            var result = await _bookService.GetBookByIdAsync(bookId);

            // Assert
            Assert.True(result.Success);
            Assert.NotNull(result.Data);
            Assert.Equal(bookId, result.Data.Id);
        }

        [Fact]
        public async Task GetBookByIdAsync_NonExistingBook_ReturnsFailure()
        {
            // Arrange
            var bookId = 999;
            _mockBookRepository.Setup(x => x.GetByIdAsync(bookId))
                .ReturnsAsync((Book)null);

            // Act
            var result = await _bookService.GetBookByIdAsync(bookId);

            // Assert
            Assert.False(result.Success);
            Assert.Equal("Book not found", result.Message);
        }

        [Fact]
        public async Task UpdateStockAsync_ValidQuantity_UpdatesStock()
        {
            // Arrange
            var bookId = 1;
            var newQuantity = 15;
            var book = new Book { Id = bookId, StockQuantity = 10 };

            _mockBookRepository.Setup(x => x.GetByIdAsync(bookId))
                .ReturnsAsync(book);
            _mockBookRepository.Setup(x => x.UpdateAsync(It.IsAny<Book>()))
                .ReturnsAsync(true);

            // Act
            var result = await _bookService.UpdateStockAsync(bookId, newQuantity);

            // Assert
            Assert.True(result.Success);
            _mockBookRepository.Verify(x => x.UpdateAsync(It.Is<Book>(b => b.StockQuantity == newQuantity)), Times.Once);
        }

        [Theory]
        [InlineData(-1)]
        [InlineData(-10)]
        public async Task UpdateStockAsync_NegativeQuantity_ReturnsFailure(int quantity)
        {
            // Arrange
            var bookId = 1;

            // Act
            var result = await _bookService.UpdateStockAsync(bookId, quantity);

            // Assert
            Assert.False(result.Success);
            Assert.Equal("Stock quantity cannot be negative", result.Message);
        }
    }
}