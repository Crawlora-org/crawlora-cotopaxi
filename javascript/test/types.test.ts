import { CotopaxiClient } from "../src/index.js";

const client = new CotopaxiClient({ apiKey: "test-key" });
void client.collectionDetails({"collection_id": "sample"});
void client.request("cotopaxi-collection-details", {"collection_id": "sample"});
const streamResponse: Promise<Response> = client.request("cotopaxi-collection-details", {"collection_id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("cotopaxi-collection-details", {"collection_id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.collectionDetails({"collection_id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("cotopaxi-collection-details", {"collection_id": "sample", "page": 1, "limit": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("cotopaxi-collection-details", {"collection_id": "sample"}, { responseType: "text" });
void rawText;


void client.collections();
void client.request("cotopaxi-collections");
// @ts-expect-error The selected operation requires its documented params.
void client.collectionDetails();
