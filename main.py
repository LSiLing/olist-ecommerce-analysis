import pandas as pd
import matplotlib.pyplot as plt
import calendar
import geobr

def main():
    customer_data = pd.read_csv('archive (1)/olist_customers_dataset.csv')
    order_items_data = pd.read_csv('archive (1)/olist_order_items_dataset.csv')
    orders_data = pd.read_csv('archive (1)/olist_orders_dataset.csv', parse_dates = ['order_purchase_timestamp'])
    payments_data = pd.read_csv('archive (1)/olist_order_payments_dataset.csv')
    products_data = pd.read_csv('archive (1)/olist_products_dataset.csv')
    geolocation = pd.read_csv('archive (1)/olist_geolocation_dataset.csv')
    translation = pd.read_csv('archive (1)/product_category_name_translation.csv')

    products_data = prepare_products(products_data, translation)
    products_and_orders = pd.merge(order_items_data, products_data, on = 'product_id')
    most_popular_categories(products_and_orders)
    shopping_season(orders_data)
    map_columns = extract_and_merge_columns(geolocation, customer_data, orders_data, payments_data)
    create_expenses_map(map_columns)
def prepare_products(products_data, translation):
    '''Cleans and translates products data'''

    products_data = products_data.drop(['product_name_lenght', 'product_description_lenght', 'product_photos_qty', 'product_weight_g', 'product_length_cm', 'product_height_cm', 'product_width_cm'], axis=1)
    dict_translations = dict(zip(translation['product_category_name'], translation['product_category_name_english']))
    products_data['product_category_name'] = products_data['product_category_name'].map(dict_translations)
    products_data['product_category_name'] = products_data['product_category_name'].fillna('unknown')

    return products_data

def most_popular_categories(products_and_orders):
    '''Returns the most popular categories and plots a bar chart'''

    counter = products_and_orders['product_category_name'].value_counts(ascending=False)[0:10]
    plt.figure(figsize=(12, 6))
    plt.bar(counter.index, counter, color='#2ecc71')
    plt.grid(axis='y', alpha=0.3)
    plt.title('Most Popular Product Categories')
    plt.xlabel('Product Category')
    plt.ylabel('Number of Orders')
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.savefig('charts/most_popular_categories.png')

def shopping_season(converted_orders):
    '''Plots a chart with shopping season'''

    month = converted_orders['order_purchase_timestamp'].dt.month
    months_ranked = month.value_counts(ascending=False).sort_index()
    month_names = [calendar.month_name[m] for m in months_ranked.index]
    plt.figure(figsize=(12, 6))
    plt.plot(month_names, months_ranked, marker='o')
    plt.xticks(rotation=90)
    plt.title('Shopping Seasonality (2016-2018)')
    plt.xlabel('Month')
    plt.ylabel('Number of Orders')
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig('charts/shopping_season.png')

def extract_and_merge_columns(geolocation, customer_data, orders_data, payments_data):
    '''Extracts and merges geo data from orders and payments'''

    geo_with_mean_loc = geolocation.groupby('geolocation_zip_code_prefix')[
        ['geolocation_lat', 'geolocation_lng']].mean()
    geo_with_mean_loc = geo_with_mean_loc.reset_index()
    cust_with_geo = pd.merge(customer_data, geo_with_mean_loc, left_on='customer_zip_code_prefix',
                             right_on='geolocation_zip_code_prefix')
    cust_geo_orders = pd.merge(cust_with_geo, orders_data, on='customer_id')
    orders_payments_cust = pd.merge(cust_geo_orders, payments_data, on='order_id')
    map_columns = orders_payments_cust[
        ['customer_id', 'customer_zip_code_prefix', 'geolocation_zip_code_prefix', 'geolocation_lat', 'geolocation_lng',
         'order_id', 'payment_value', 'customer_state']]
    return map_columns

def create_expenses_map(map_columns):
    '''Plots a map with expenses per region'''

    regional_expenses = map_columns.groupby('customer_state')['payment_value'].sum().reset_index()
    regional_expenses['payment_value'] = regional_expenses['payment_value'] / 1000000
    states = geobr.read_state(year=2019)
    states_expenses = pd.merge(states, regional_expenses, left_on='abbrev_state', right_on='customer_state')

    fig, ax = plt.subplots(figsize=(20, 15), dpi=150)
    ax.axis("off")
    ax.set_facecolor('black')
    fig.patch.set_facecolor('black')

    states_expenses.plot(
        column="payment_value", ax=ax,
        cmap='YlOrRd', legend=True, edgecolor='white',
        legend_kwds={'label': 'Total expenses (millions BRL)',
                     'orientation': 'horizontal',
                     'shrink': 0.5,
                     'pad': 0.02}
    )
    ax.set_title('E-commerce Expenses per Region (Brazil)',
                 fontsize=22, pad=15, color='white', fontweight='bold')

    cbar = ax.get_figure().axes[-1]
    cbar.tick_params(colors='white')
    cbar.xaxis.label.set_color('white')

    plt.tight_layout()
    plt.savefig('charts/expenses_map.png', facecolor='black', bbox_inches='tight')

if __name__ == '__main__':
    main()

