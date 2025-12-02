import graphene

# -----------------------------
# Product Type Definition
# -----------------------------

class CategoryType(graphene.ObjectType):
    id = graphene.ID()
    name = graphene.String()


class ProductType(graphene.ObjectType):
    id = graphene.ID()
    name = graphene.String()
    price = graphene.Float()
    category = graphene.Field(CategoryType)


# -----------------------------
# Query Field Declarations
# -----------------------------

class Query(graphene.ObjectType):
    products = graphene.List(ProductType)
    product = graphene.Field(ProductType, id=graphene.ID(required=True))

    def resolve_products(self, info):
        # Mock database data (replace with ORM)
        return [
            {"id": 1, "name": "Phone", "price": 500.00, "category": {"id": 1, "name": "Electronics"}},
            {"id": 2, "name": "Shoes", "price": 60.00, "category": {"id": 3, "name": "Fashion"}},
        ]

    def resolve_product(self, info, id):
        return {"id": id, "name": "Headphones", "price": 120.00, "category": {"id": 1, "name": "Electronics"}}


# -----------------------------
# Mutations (Create, Update, Delete)
# -----------------------------

class CreateProduct(graphene.Mutation):
    class Arguments:
        name = graphene.String(required=True)
        price = graphene.Float(required=True)
        category_id = graphene.ID(required=True)

    product = graphene.Field(ProductType)

    def mutate(self, info, name, price, category_id):
        new_product = {"id": 99, "name": name, "price": price, "category": {"id": category_id}}
        return CreateProduct(product=new_product)


class UpdatePrice(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        price = graphene.Float(required=True)

    product = graphene.Field(ProductType)

    def mutate(self, info, id, price):
        updated = {"id": id, "name": "Updated Product", "price": price, "category": {"id": 1}}
        return UpdatePrice(product=updated)


class DeleteProduct(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)

    message = graphene.String()

    def mutate(self, info, id):
        return DeleteProduct(message=f"Product {id} deleted successfully!")


class Mutation(graphene.ObjectType):
    create_product = CreateProduct.Field()
    update_price = UpdatePrice.Field()
    delete_product = DeleteProduct.Field()


# -----------------------------
# Export Final Schema
# -----------------------------
schema = graphene.Schema(query=Query, mutation=Mutation)
