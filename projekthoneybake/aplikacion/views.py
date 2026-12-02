from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .form import OrderForm, ReviewForm
from .models import Category, Contact, Product, Item, Review




# Create your views here.
def home(request):
    categories = Category.objects.all()
    context = {"categories": categories}
    return render(request, "home.html", context)


def category_products(slug):
    detail_cat = get_object_or_404(
        Category,
        category_slug__iexact=slug
    )

    products = Product.objects.filter(
        product_category=detail_cat
    ).prefetch_related("reviews")

    return detail_cat, products


def render_category_page(request, slug, template_name):
    categories = Category.objects.all()
    detail_cat, category_product = category_products(slug)
    context = {"categories": categories, "detail_cat": detail_cat, "category_product": category_product}
    return render(request, template_name, context)


def torta(request):
    return render_category_page(request, "torta", "category.html")


def embelsira(request):
    return render_category_page(request, "embelsira", "category.html")


def biskota(request):
    return render_category_page(request, "biskota", "category.html")


def macaroons(request):
    return render_category_page(request, "macaroons", "category.html")


def panetone(request):
    return render_category_page(request, "panetone", "category.html")


def akullore(request):
    return render_category_page(request, "akullore", "category.html")


def about(request):
    categories = Category.objects.all()
    context = {"categories": categories}
    return render(request, "about.html", context)

def search(request):
    searchInfo = request.GET.get("search_input", "").strip()

    if searchInfo:
        allFoundInfos = Product.objects.filter(
            name__icontains=searchInfo
        )
    else:
        allFoundInfos = Product.objects.none()

    context = {
        "allFoundInfos": allFoundInfos,
        "searchInfo": searchInfo,
    }

    return render(request, "search.html", context)


def contact(request):
    products = Product.objects.all()
    selected_product = request.GET.get("product", "")

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        address = request.POST.get("address")
        order = request.POST.get("order")
        message = request.POST.get("message")

        if name and email and message:
            Contact.objects.create(
                contact_name=name,
                contact_email=email,
                contact_phone=phone,
                contact_address=address,
                contact_order=order,
                contact_comment=message,
            )

            messages.success(
                request,
                "Mesazhi u dërgua me sukses!"
            )

            return redirect("contactPage")

        messages.error(
            request,
            "Ju lutem plotësoni të gjitha fushat e detyrueshme."
        )

    return render(request, "contact.html", {
        "products": products,
        "selected_product": selected_product
    })

def category(request, slug):
    return render_category_page(request, slug, "category.html")

def products(request):
    products = Product.objects.all()

    query = request.GET.get("q")

    if query:
        products = products.filter(name__icontains=query)

    return render(request, "product_detail.html", {
        "products": products
    })

def order(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == "POST":
        form = OrderForm(request.POST)

        if form.is_valid():
            new_order = form.save(commit=False)
            new_order.product = product
            new_order.save()

            messages.success(request, "Porosia u dërgua me sukses!")
            return redirect("contactPage")
    else:
        form = OrderForm()

    return render(request, "order.html", {
        "product": product,
        "form": form
    })
def add_review(request, product_id):

    product = get_object_or_404(Product, id=product_id)

    if request.method == "POST":

        form = ReviewForm(request.POST)

        if form.is_valid():

            review = form.save(commit=False)
            review.product = product
            review.is_approved = False
            review.save()

            messages.success(
                request,
                "Review-ja u dërgua me sukses dhe është në pritje të aprovimit."
            )

            return redirect(
                "categoryPage",
                slug=product.product_category.category_slug
            )

    else:
        form = ReviewForm()

    return render(
        request,
        "add_review.html",
        {
            "form": form,
            "product": product,
        }
    )
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)

    reviews = Review.objects.filter(
        product=product,
        is_approved=True
    ).order_by("-created_at")

    return render(request, "product_detail.html", {
        "product": product,
        "reviews": reviews,
    })