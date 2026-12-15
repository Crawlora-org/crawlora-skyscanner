use crawlora_skyscanner::{
    Client, ModelSkyscannerAutosuggestResponseDoc, SkyscannerPlacesAutosuggestParams,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .skyscanner
        .places_autosuggest(SkyscannerPlacesAutosuggestParams {
            query: Some("London".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelSkyscannerAutosuggestResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
