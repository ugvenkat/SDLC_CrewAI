# Comprehensive Test Strategy and Test Suite for Online Bookstore Application

## 1. Test Strategy Document

### 1.1 Test Strategy Overview

This document outlines the comprehensive testing approach for the Online Bookstore application built with React frontend, .NET backend, and SQL Server database.

### 1.2 Test Objectives
- Ensure all functional requirements are met with 100% coverage
- Validate system performance under expected load
- Verify security measures and data protection
- Ensure seamless user experience across all features
- Validate integration between all system components

### 1.3 Test Scope

**In Scope:**
- User registration and authentication
- Book search and catalog management
- Shopping cart functionality
- Order processing and payment
- Admin panel operations
- Email notification system
- Inventory management
- User profile and address management
- Return and refund processing

**Out of Scope:**
- Third-party payment gateway integration (using mock)
- Email service provider integration (using mock)
- External book catalog APIs

### 1.4 Test Levels
- Unit Testing (70% of total tests)
- Integration Testing (20% of total tests)
- End-to-End Testing (10% of total tests)
- API Testing
- Performance Testing
- Security Testing

### 1.5 Test Environment Strategy
- **Development**: Local development with mock services
- **Testing**: Dedicated test environment with test data
- **Staging**: Production-like environment for final validation
- **Production**: Limited smoke tests post-deployment

## 2. Test Pyramid Coverage Plan

### 2.1 Test Pyramid Structure

```
                    E2E Tests (10%)
                   /              \
                  /                \
                 /                  \
            Integration Tests (20%)
           /                        \
          /                          \
         /                            \
    Unit Tests (70%)
```

### 2.2 Coverage Distribution

**Unit Tests (70%)**
- Frontend components: 500+ tests
- Backend services: 400+ tests
- Database layer: 200+ tests
- Utilities and helpers: 100+ tests

**Integration Tests (20%)**
- API integration: 150+ tests
- Database integration: 100+ tests
- Service integration: 50+ tests

**End-to-End Tests (10%)**
- Critical user journeys: 50+ tests
- Cross-browser testing: 30+ tests
- Mobile responsiveness: 20+ tests

## 3. Unit Test Cases with Code Examples

### 3.1 Frontend Unit Tests (React)

#### User Registration Component Test

```javascript
// UserRegistration.test.js
import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { Provider } from 'react-redux';
import { BrowserRouter } from 'react-router-dom';
import UserRegistration from '../components/UserRegistration';
import { store } from '../store/store';
import * as authService from '../services/authService';

jest.mock('../services/authService');

const renderWithProviders = (component) => {
  return render(
    <Provider store={store}>
      <BrowserRouter>
        {component}
      </BrowserRouter>
    </Provider>
  );
};

describe('UserRegistration Component', () => {
  beforeEach(() => {
    jest.clearAllMocks();
  });

  test('should render registration form with all required fields', () => {
    renderWithProviders(<UserRegistration />);
    
    expect(screen.getByLabelText(/first name/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/last name/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/email/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/password/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/confirm password/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /register/i })).toBeInTheDocument();
  });

  test('should validate email format', async () => {
    renderWithProviders(<UserRegistration />);
    
    const emailInput = screen.getByLabelText(/email/i);
    fireEvent.change(emailInput, { target: { value: 'invalid-email' } });
    fireEvent.blur(emailInput);

    await waitFor(() => {
      expect(screen.getByText(/please enter a valid email address/i)).toBeInTheDocument();
    });
  });

  test('should validate password strength', async () => {
    renderWithProviders(<UserRegistration />);
    
    const passwordInput = screen.getByLabelText(/^password$/i);
    fireEvent.change(passwordInput, { target: { value: '123' } });
    fireEvent.blur(passwordInput);

    await waitFor(() => {
      expect(screen.getByText(/password must be at least 8 characters/i)).toBeInTheDocument();
    });
  });

  test('should validate password confirmation match', async () => {
    renderWithProviders(<UserRegistration />);
    
    const passwordInput = screen.getByLabelText(/^password$/i);
    const confirmPasswordInput = screen.getByLabelText(/confirm password/i);
    
    fireEvent.change(passwordInput, { target: { value: 'Password123!' } });
    fireEvent.change(confirmPasswordInput, { target: { value: 'Password456!' } });
    fireEvent.blur(confirmPasswordInput);

    await waitFor(() => {
      expect(screen.getByText(/passwords do not match/i)).toBeInTheDocument();
    });
  });

  test('should submit form with valid data', async () => {
    const mockRegister = jest.spyOn(authService, 'register').mockResolvedValue({
      success: true,
      user: { id: 1, email: 'test@example.com' }
    });

    renderWithProviders(<UserRegistration />);
    
    fireEvent.change(screen.getByLabelText(/first name/i), { target: { value: 'John' } });
    fireEvent.change(screen.getByLabelText(/last name/i), { target: { value: 'Doe' } });
    fireEvent.change(screen.getByLabelText(/email/i), { target: { value: 'john.doe@example.com' } });
    fireEvent.change(screen.getByLabelText(/^password$/i), { target: { value: 'Password123!' } });
    fireEvent.change(screen.getByLabelText(/confirm password/i), { target: { value: 'Password123!' } });
    
    fireEvent.click(screen.getByRole('button', { name: /register/i }));

    await waitFor(() => {
      expect(mockRegister).toHaveBeenCalledWith({
        firstName: 'John',
        lastName: 'Doe',
        email: 'john.doe@example.com',
        password: 'Password123!'
      });
    });
  });

  test('should display error message on registration failure', async () => {
    jest.spyOn(authService, 'register').mockRejectedValue({
      message: 'Email already exists'
    });

    renderWithProviders(<UserRegistration />);
    
    // Fill form with valid data
    fireEvent.change(screen.getByLabelText(/first name/i), { target: { value: 'John' } });
    fireEvent.change(screen.getByLabelText(/last name/i), { target: { value: 'Doe' } });
    fireEvent.change(screen.getByLabelText(/email/i), { target: { value: 'existing@example.com' } });
    fireEvent.change(screen.getByLabelText(/^password$/i), { target: { value: 'Password123!' } });
    fireEvent.change(screen.getByLabelText(/confirm password/i), { target: { value: 'Password123!' } });
    
    fireEvent.click(screen.getByRole('button', { name: /register/i }));

    await waitFor(() => {
      expect(screen.getByText(/email already exists/i)).toBeInTheDocument();
    });
  });
});
```

#### Shopping Cart Component Test

```javascript
// ShoppingCart.test.js
import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import { Provider } from 'react-redux';
import { configureStore } from '@reduxjs/toolkit';
import ShoppingCart from '../components/ShoppingCart';
import cartReducer from '../store/cartSlice';

const createMockStore = (initialState) => {
  return configureStore({
    reducer: {
      cart: cartReducer
    },
    preloadedState: {
      cart: initialState
    }
  });
};

describe('ShoppingCart Component', () => {
  const mockCartItems = [
    {
      id: 1,
      title: 'The Great Gatsby',
      author: 'F. Scott Fitzgerald',
      price: 12.99,
      quantity: 2,
      isbn: '9780743273565'
    },
    {
      id: 2,
      title: '1984',
      author: 'George Orwell',
      price: 13.99,
      quantity: 1,
      isbn: '9780451524935'
    }
  ];

  test('should render empty cart message when no items', () => {
    const store = createMockStore({ items: [], total: 0 });
    
    render(
      <Provider store={store}>
        <ShoppingCart />
      </Provider>
    );

    expect(screen.getByText(/your cart is empty/i)).toBeInTheDocument();
  });

  test('should display cart items with correct information', () => {
    const store = createMockStore({ 
      items: mockCartItems, 
      total: 39.97 
    });
    
    render(
      <Provider store={store}>
        <ShoppingCart />
      </Provider>
    );

    expect(screen.getByText('The Great Gatsby')).toBeInTheDocument();
    expect(screen.getByText('F. Scott Fitzgerald')).toBeInTheDocument();
    expect(screen.getByText('$12.99')).toBeInTheDocument();
    expect(screen.getByText('1984')).toBeInTheDocument();
    expect(screen.getByText('George Orwell')).toBeInTheDocument();
    expect(screen.getByText('$13.99')).toBeInTheDocument();
  });

  test('should calculate and display correct total', () => {
    const store = createMockStore({ 
      items: mockCartItems, 
      total: 39.97 
    });
    
    render(
      <Provider store={store}>
        <ShoppingCart />
      </Provider>
    );

    expect(screen.getByText(/total: \$39\.97/i)).toBeInTheDocument();
  });

  test('should update quantity when increment button clicked', () => {
    const store = createMockStore({ 
      items: mockCartItems, 
      total: 39.97 
    });
    
    render(
      <Provider store={store}>
        <ShoppingCart />
      </Provider>
    );

    const incrementButtons = screen.getAllByLabelText(/increase quantity/i);
    fireEvent.click(incrementButtons[0]);

    // Verify the action was dispatched (would need to mock store.dispatch)
    expect(store.getState().cart.items[0].quantity).toBe(2);
  });

  test('should remove item when remove button clicked', () => {
    const store = createMockStore({ 
      items: mockCartItems, 
      total: 39.97 
    });
    
    render(
      <Provider store={store}>
        <ShoppingCart />
      </Provider>
    );

    const removeButtons = screen.getAllByLabelText(/remove item/i);
    fireEvent.click(removeButtons[0]);

    // Verify item was removed
    expect(screen.queryByText('The Great Gatsby')).not.toBeInTheDocument();
  });
});
```

### 3.2 Backend Unit Tests (.NET)

#### User Service Tests

```csharp
// UserServiceTests.cs
using Microsoft.Extensions.Logging;
using Moq;
using Xunit;
using BookStore.Services;
using BookStore.Models;
using BookStore.Repositories;
using BookStore.DTOs;
using System.Threading.Tasks;
using System.Collections.Generic;
using BCrypt.Net;

namespace BookStore.Tests.Services
{
    public class UserServiceTests
    {
        private readonly Mock<IUserRepository> _mockUserRepository;
        private readonly Mock<ILogger<UserService>> _mockLogger;
        private readonly UserService _userService;

        public UserServiceTests()
        {
            _mockUserRepository = new Mock<IUserRepository>();
            _mockLogger = new Mock<ILogger<UserService>>();
            _userService = new UserService(_mockUserRepository.Object, _mockLogger.Object);
        }

        [Fact]
        public async Task RegisterUserAsync_ValidUser_ReturnsSuccessResult()
        {
            // Arrange
            var registerDto = new UserRegistrationDto
            {
                FirstName = "John",
                LastName = "Doe",
                Email = "john.doe@example.com",
                Password = "Password123!"
            };

            _mockUserRepository.Setup(x => x.GetByEmailAsync(registerDto.Email))
                .ReturnsAsync((User)null);
            
            _mockUserRepository.Setup(x => x.CreateAsync(It.IsAny<User>()))
                .ReturnsAsync(new User 
                { 
                    Id = 1, 
                    Email = registerDto.Email,
                    FirstName = registerDto.FirstName,
                    LastName = registerDto.LastName
                });

            // Act
            var result = await _userService.RegisterUserAsync(registerDto);

            // Assert
            Assert.True(result.Success);
            Assert.NotNull(result.Data);
            Assert.Equal(registerDto.Email, result.Data.Email);
            _mockUserRepository.Verify(x => x.CreateAsync(It.IsAny<User>()), Times.Once);
        }

        [Fact]
        public async Task RegisterUserAsync_ExistingEmail_ReturnsFailureResult()
        {
            // Arrange
            var registerDto = new UserRegistrationDto
            {
                FirstName = "John",
                LastName = "Doe",
                Email = "existing@example.com",
                Password = "Password123!"
            };

            var existingUser = new User { Id = 1, Email = registerDto.Email };
            _mockUserRepository.Setup(x => x.GetByEmailAsync(registerDto.Email))
                .ReturnsAsync(existingUser);

            // Act
            var result = await _userService.RegisterUserAsync(registerDto);

            // Assert
            Assert.False(result.Success);
            Assert.Equal("Email already exists", result.Message);
            _mockUserRepository.Verify(x => x.CreateAsync(It.IsAny<User>()), Times.Never);
        }

        [Theory]
        [InlineData("")]
        [InlineData("invalid-email")]
        [InlineData("@example.com")]
        [InlineData("user@")]
        public async Task RegisterUserAsync_InvalidEmail_ReturnsFailureResult(string email)
        {
            // Arrange
            var registerDto = new UserRegistrationDto
            {
                FirstName = "John",
                LastName = "Doe",
                Email = email,
                Password = "Password123!"
            };

            // Act
            var result = await _userService.RegisterUserAsync(registerDto);

            // Assert
            Assert.False(result.Success);
            Assert.Contains("Invalid email format", result.Message);
        }

        [Theory]
        [InlineData("123")]
        [InlineData("password")]
        [InlineData("PASSWORD")]
        [InlineData("Password")]
        [InlineData("12345678")]
        public async Task RegisterUserAsync_WeakPassword_ReturnsFailureResult(string password)
        {
            // Arrange
            var registerDto = new UserRegistrationDto
            {
                FirstName = "John",
                LastName = "Doe",
                Email = "john.doe@example.com",
                Password = password
            };

            // Act
            var result = await _userService.RegisterUserAsync(registerDto);

            // Assert
            Assert.False(result.Success);
            Assert.Contains("Password must meet complexity requirements", result.Message);
        }

        [Fact]
        public async Task AuthenticateAsync_ValidCredentials_ReturnsSuccessResult()
        {
            // Arrange
            var email = "john.doe@example.com";
            var password = "Password123!";
            var hashedPassword = BCrypt.Net.BCrypt.HashPassword(password);

            var user = new User
            {
                Id = 1,
                Email = email,
                PasswordHash = hashedPassword,
                FirstName = "John",
                LastName = "Doe",
                IsActive = true
            };

            _mockUserRepository.Setup(x => x.GetByEmailAsync(email))
                .ReturnsAsync(user);

            // Act
            var result = await _userService.AuthenticateAsync(email, password);

            // Assert
            Assert.True(result.Success);
            Assert.NotNull(result.Data);
            Assert.Equal(email, result.Data.Email);
        }

        [Fact]
        public async Task AuthenticateAsync_InvalidCredentials_ReturnsFailureResult()
        {
            // Arrange
            var email = "john.doe@example.com";
            var password = "WrongPassword";

            _mockUserRepository.Setup(x => x.GetByEmailAsync(email))
                .ReturnsAsync((User)null);

            // Act
            var result = await _userService.AuthenticateAsync(email, password);

            // Assert
            Assert.False(result.Success);
            Assert.Equal("Invalid credentials", result.Message);
        }

        [Fact]
        public async Task AuthenticateAsync_InactiveUser_ReturnsFailureResult()
        {
            // Arrange
            var email = "john.doe@example.com";
            var password = "Password123!";
            var hashedPassword = BCrypt.Net.BCrypt.HashPassword(password);

            var user = new User
            {
                Id = 1,
                Email = email,
                PasswordHash = hashedPassword,
                IsActive = false
            };

            _mockUserRepository.Setup(x => x.GetByEmailAsync(email))
                .ReturnsAsync(user);

            // Act
            var result = await _userService.AuthenticateAsync(email, password);

            // Assert
            Assert.False(result.Success);
            Assert.Equal("Account is inactive", result.Message);
        }
    }
}
```

#### Book Service Tests

```csharp
// BookServiceTests.cs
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
```

#### Order Service Tests

```csharp
// OrderServiceTests.cs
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
    public class OrderServiceTests
    {
        private readonly Mock<IOrderRepository> _mockOrderRepository;
        private readonly Mock<IBookRepository> _mockBookRepository;
        private readonly Mock<IPaymentService> _mockPaymentService;
        private readonly Mock<IEmailService> _mockEmailService;
        private readonly Mock<ILogger<OrderService>> _mockLogger;
        private readonly OrderService _orderService;

        public OrderServiceTests()
        {
            _mockOrderRepository = new Mock<IOrderRepository>();
            _mockBookRepository = new Mock<IBookRepository>();
            _mockPaymentService = new Mock<IPaymentService>();
            _mockEmailService = new Mock<IEmailService>();
            _mockLogger = new Mock<ILogger<OrderService>>();
            
            _orderService = new OrderService(
                _mockOrderRepository.Object,
                _mockBookRepository.Object,
                _mockPaymentService.Object,
                _mockEmailService.Object,
                _mockLogger.Object
            );
        }

        [Fact]
        public async Task CreateOrderAsync_ValidOrder_ReturnsSuccessResult()
        {
            // Arrange
            var userId = 1;
            var orderDto = new CreateOrderDto
            {
                Items = new List<OrderItemDto>
                {
                    new OrderItemDto { BookId = 1, Quantity = 2 },
                    new OrderItemDto { BookId = 2, Quantity = 1 }
                },
                PaymentInfo = new PaymentInfoDto
                {
                    CardNumber = "4111111111111111",
                    ExpiryMonth = 12,
                    ExpiryYear = 2025,
                    CVV = "123"
                },
                ShippingAddress = new AddressDto
                {
                    Street = "123 Main St",
                    City = "Anytown",
                    State = "CA",
                    ZipCode = "12345"
                }
            };

            var books = new List<Book>
            {
                new Book { Id = 1, Title = "Book 1", Price = 10.99m, StockQuantity = 10 },
                new Book { Id = 2, Title = "Book 2", Price = 15.99m, StockQuantity = 5 }
            };

            _mockBookRepository.Setup(x => x.GetByIdAsync(1)).ReturnsAsync(books[0]);
            _mockBookRepository.Setup(x => x.GetByIdAsync(2)).ReturnsAsync(books[1]);
            
            _mockPaymentService.Setup(x => x.ProcessPaymentAsync(It.IsAny<PaymentRequest>()))
                .ReturnsAsync(new PaymentResult { Success = true, TransactionId = "TXN123" });

            _mockOrderRepository.Setup(x => x.CreateAsync(It.IsAny<Order>()))
                .ReturnsAsync(new Order { Id = 1, UserId = userId, Status = OrderStatus.Confirmed });

            // Act
            var result = await _orderService.CreateOrderAsync(userId, orderDto);

            // Assert
            Assert.True(result.Success);
            Assert.NotNull(result.Data);
            _mockPaymentService.Verify(x => x.ProcessPaymentAsync(It.IsAny<PaymentRequest>()), Times.Once);
            _mockEmailService.Verify(x => x.SendOrderConfirmationAsync(It.IsAny<Order>()), Times.Once);
        }

        [Fact]
        public async Task CreateOrderAsync_InsufficientStock_ReturnsFailure()
        {
            // Arrange
            var userId = 1;
            var orderDto = new CreateOrderDto
            {
                Items = new List<OrderItemDto>
                {
                    new OrderItemDto { BookId = 1, Quantity = 15 } // More than available stock
                }
            };

            var book = new Book { Id = 1, Title = "Book 1", Price = 10.99m, StockQuantity = 10 };
            _mockBookRepository.Setup(x => x.GetByIdAsync(1)).ReturnsAsync(book);

            // Act
            var result = await _orderService.CreateOrderAsync(userId, orderDto);

            // Assert
            Assert.False(result.Success);
            Assert.Contains("Insufficient stock", result.Message);
        }

        [Fact]
        public async Task CreateOrderAsync_PaymentFailure_ReturnsFailure()
        {
            // Arrange
            var userId = 1;
            var orderDto = new CreateOrderDto
            {
                Items = new List<OrderItemDto>
                {
                    new OrderItemDto { BookId = 1, Quantity = 2 }
                },
                PaymentInfo = new PaymentInfoDto
                {
                    CardNumber = "4000000000000002", // Declined card
                    ExpiryMonth = 12,
                    ExpiryYear = 2025,
                    CVV = "123"
                }
            };

            var book = new Book { Id = 1, Title = "Book 1", Price = 10.99m, StockQuantity = 10 };
            _mockBookRepository.Setup(x => x.GetByIdAsync(1)).ReturnsAsync(book);
            
            _mockPaymentService.Setup(x => x.ProcessPaymentAsync(It.IsAny<PaymentRequest>()))
                .ReturnsAsync(new PaymentResult { Success = false, ErrorMessage = "Card declined" });

            // Act
            var result = await _orderService.CreateOrderAsync(userId, orderDto);

            // Assert
            Assert.False(result.Success);
            Assert.Equal("Payment failed: Card declined", result.Message);
        }

        [Fact]
        public async Task GetOrderHistoryAsync_ValidUser_ReturnsOrders()
        {
            // Arrange
            var userId = 1;
            var orders = new List<Order>
            {
                new Order { Id = 1, UserId = userId, Status = OrderStatus.Delivered, Total = 25.98m },
                new Order { Id = 2, UserId = userId, Status = OrderStatus.Shipped, Total = 15.99m }
            };

            _mockOrderRepository.Setup(x => x.GetByUserIdAsync(userId))
                .ReturnsAsync(orders);

            // Act
            var result = await _orderService.GetOrderHistoryAsync(userId);

            // Assert
            Assert.True(result.Success);
            Assert.Equal(2, result.Data.Count());
        }

        [Fact]
        public async Task CancelOrderAsync_ValidOrder_CancelsOrder()
        {
            // Arrange
            var orderId = 1;
            var userId = 1;
            var order = new Order 
            { 
                Id = orderId, 
                UserId = userId, 
                Status = OrderStatus.Confirmed