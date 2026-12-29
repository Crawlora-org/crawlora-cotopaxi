import { CotopaxiClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new CotopaxiClient({ apiKey });

  const products = await client.products({ limit: 2 });
  console.log("products", products);
  const product = await client.product({ handle: "rayu-rain-parka-womens" });
  console.log("product", product);
