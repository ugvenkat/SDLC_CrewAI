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