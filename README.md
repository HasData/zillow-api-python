# Zillow Scraper API for Python

Search Zillow listings and get full property details as JSON with the [Zillow Scraper API](https://hasdata.com/apis/zillow-api?utm_source=github&utm_medium=syndication&utm_campaign=zillow-api-python) from HasData.

[Get an API key](https://app.hasdata.com/sign-up?utm_source=github&utm_medium=syndication&utm_campaign=zillow-api-python) | [API documentation](https://docs.hasdata.com/apis/zillow/listing?utm_source=github&utm_medium=syndication&utm_campaign=zillow-api-python)

> HasData is an independent service and is not affiliated with, endorsed by, or sponsored by Zillow Group, Inc. Zillow is a trademark of its respective owner.

## Install

```bash
pip install zillow-api-s
```

## Quick start

```python
from zillow_api import ZillowAPI

client = ZillowAPI("YOUR_API_KEY")

result = client.search({
    "keyword": "New York, NY",
    "type": "forSale",
    "price[min]": 1000000,
    "price[max]": 2000000,
    "homeTypes": ["house", "apartment"],
})

for listing in result.get("properties", []):
    print(listing.get("price"), listing.get("addressRaw"), listing["url"])
```

## Methods and parameters

| Method | What it does |
| --- | --- |
| `search(params)` | Searches listings by location and filters |
| `property(params)` | Returns one property by its `url`: price history, tax history, Zestimate, schools, agent, description and photos |

Get one property:

```python
result = client.property({"url": "https://www.zillow.com/homedetails/301-E-79th-St-APT-23S-New-York-NY-10075/31543731_zpid/"})

print(result.get("property"))
```

Add `"extractAgentEmails": True` to also look for the agent's email. It costs extra credits.

Parameters of `search`:

| Parameter | What it does |
| --- | --- |
| `keyword` | Required. Location to search, for example `Austin, TX` |
| `type` | Required. `forSale`, `forRent` or `sold` |
| `sort` | `newest`, `priceLowToHigh`, `priceHighToLow`, `homesForYou`, `squareFeet`, `lotSize` and others |
| `price[min]`, `price[max]` | Price range. `beds`, `baths`, `yearBuilt`, `squareFeet` and `lotSize` work the same way |
| `homeTypes` | List: `house`, `townhome`, `multiFamily`, `condo`, `lot`, `apartment`, `manufactured` |
| `listingPublishOptions` | List: `ownerPosted`, `agentListed`, `newConstruction`, `foreclosures`, `auctions`, `foreclosed`, `preForeclosures` |
| `pets` | List: `allowsLargeDogs`, `allowsSmallDogs`, `allowsCats` |
| `otherAmenities` | List: `ac`, `pool`, `waterfront`, `onsiteParking`, `inUnitLaundry` and others |
| `mustHaveGarage`, `singleStoryOnly`, `hide55plusCommunities` | `True` or `False` |
| `daysOnZillow` | `1`, `7`, `14`, `30`, `90`, `6m`, `12m`, `24m`, `36m` |
| `keywords` | Extra words to refine the search |
| `page` | Page number |

All parameters are in the documentation: [search](https://docs.hasdata.com/apis/zillow/listing?utm_source=github&utm_medium=syndication&utm_campaign=zillow-api-python) and [property](https://docs.hasdata.com/apis/zillow/property?utm_source=github&utm_medium=syndication&utm_campaign=zillow-api-python).

## Response

Shortened:

```json
{
  "requestMetadata": {"id": "9f1c3516-987e-46f5-b621-a0d435c0a632", "status": "ok"},
  "searchInformation": {"totalResults": 2588},
  "properties": [
    {
      "id": "29394634",
      "url": "https://www.zillow.com/homedetails/5-Kern-Ramble-St-Austin-TX-78722/29394634_zpid/",
      "homeType": "SINGLE_FAMILY",
      "status": "FOR_SALE",
      "currency": "$",
      "price": 579000,
      "rentZestimate": 2598,
      "daysOnZillow": 1,
      "area": 1448,
      "address": {"street": "5 Kern Ramble St", "city": "Austin", "state": "TX", "zipcode": "78722"},
      "latitude": 30.289158,
      "longitude": -97.71697,
      "beds": 2,
      "baths": 2
    }
  ]
}
```

If nothing matches, the result has an `error` key with the reason and no `properties` or `property` key.

## Errors

The client raises `ValueError` with the reason:

- **401**: the API key is wrong.
- **422**: a parameter is missing or invalid. The exception also has `validation_errors`, a list with each field and the rule it broke.
- **429**: too many requests at the same time for your plan. Wait for a running request to finish, then try again.

```python
try:
    client.search({"type": "forSale"})
except ValueError as error:
    print(error)
    print(getattr(error, "validation_errors", None))
```

Network problems raise the usual `requests` exceptions. A request waits up to 300 seconds. To change that, pass `timeout` to the constructor.

## Free plan

The free plan includes 1,000 credits every month, no credit card required. See [plans and pricing](https://hasdata.com/prices?utm_source=github&utm_medium=syndication&utm_campaign=zillow-api-python).

## License

MIT
