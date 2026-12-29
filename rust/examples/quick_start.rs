use crawlora_cotopaxi::{Client, CotopaxiProductsParams, ModelShopifybrandsProductsResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .cotopaxi
        .products(CotopaxiProductsParams {
            limit: Some(2),
            ..Default::default()
        })
        .await?;
    let data: ModelShopifybrandsProductsResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
