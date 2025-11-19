from urllib import request
from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import render,redirect
from .models import BookTable
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, authenticate
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import views as auth_views
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.contrib import messages
from .models import *
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse




# Create your views here.
def Homeview(Request):
    
    return render(Request,'Home.html')


@login_required(login_url='/login/')
def booktable(Request):
    if Request.method == 'POST':
        name = Request.POST.get('user_name')
        phone_number = Request.POST.get('phone_number')
        email = Request.POST.get('user_email')
        total_person = Request.POST.get('total_person')
        booking_data = Request.POST.get('booking_data')

        # Validate the form data
        if name != '' and len(phone_number) == 10 and email != '' and total_person != '0' and booking_data != '':
            # Save the booking data to the database
            data = BookTable(Name=name, Phone_number=phone_number,
                             Email=email, Total_person=total_person,
                             Booking_date=booking_data)
            data.save()

            # Send confirmation email
            subject = 'Booking Confirmation'
            message = f"Hello {name},\n\nYour booking has been successfully received.\n" \
                      f"Booking details:\nTotal persons: {total_person}\n" \
                      f"Booking date: {booking_data}\n\nThank you for choosing us!"
            
            recipient_list = [email]  # The email of the user

            # Send the confirmation email
        

            # Add success message
            messages.success(Request, 'Booking request submitted successfully! Please check your confirmation email.')

            # Redirect or render a feedback page with success message
            return render(Request, 'feedback.html', {'success': 'Booking request submitted successfully! Please check your confirmation email.'})

    # Render the book_table.html template and pass the API key to it
    return render(Request, 'book_table.html')
@login_required(login_url='/login/')   
def menu(Request):
    items =  Items.objects.all()
    list = ItemList.objects.all()
    return render(Request ,'menu.html', {'items': items, 'list': list})
@login_required(login_url='/login/')
def about(Request):
    return render(Request,'about.html')
@login_required(login_url='/login/')
def FeedbackView(request):

    return render(request,'feedback.html')
@login_required(login_url='/login/')
def add_to_cart(request):
    if request.method == 'POST' and request.user.is_authenticated:
        item_id = request.POST.get('item_id')
        item = get_object_or_404(Items, id=item_id)
        
        print(f'Item ID: {item_id}')  # Debug print
        print(f'Item: {item.Item_name}, Price: {item.Price}')  # Debug print

        # Retrieve or initialize the cart from the session
        cart = request.session.get('cart', {})
        print(f'Cart before update: {cart}')  # Debug print

        # Update the cart
        if item_id in cart:
            cart[item_id]['quantity'] += 1
        else:
            cart[item_id] = {
                'name': item.Item_name,
                'price': item.Price,
                'quantity': 1
            }

        request.session['cart'] = cart
        print(f'Cart after update: {cart}')  # Debug print

        return JsonResponse({'message': 'Item added to cart', 'cart': cart})
    else:
        print('Invalid request')  # Debug print
        return JsonResponse({'error': 'Invalid request'}, status=400)
@login_required(login_url='/login/')
def get_cart_items(request):
    pass
def loginview(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('Home')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})
def signupview(request):
    
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # auto-login after signup
            return redirect('Home')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})
def logoutview(Request):
    logout(Request)  # Logs out and clears session
    messages.success(Request, "You have been logged out successfully.")
    return redirect('Home')  # Use the name of your home URL
    






