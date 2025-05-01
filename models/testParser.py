from models.BuildInfo import BuildInfo
from models.DealerInfo import DealerInfo
from models.VehicleListing import VehicleListing


from models.BuildInfo import BuildInfo
from models.DealerInfo import DealerInfo
from models.VehicleListing import VehicleListing


class TestParser:
    def flatten_all_marketcheck_results(self, data: dict) -> list[VehicleListing]:
        all_vehicles_listings = []
        failed_count = 0
        total_input = sum(len(response.get("listings", [])) for response in data.values())

        for (make, model), response in data.items():
            for listing in response.get("listings", []):
                try:
                    vehicle_listing = self.map_raw_listing_to_vehicle(listing)
                    all_vehicles_listings.append(vehicle_listing)
                except Exception as e:
                    failed_count += 1
                    listing_id = listing.get("id", "UNKNOWN_ID")
                    print(f"❌ Failed to parse listing for {make} {model} (ID: {listing_id}): {e}")

        print(f"\n✅ Total listings input: {total_input}")
        print(f"✅ Successfully parsed listings: {len(all_vehicles_listings)}")
        print(f"⚠️ Listings dropped due to exception: {failed_count}\n")

        return all_vehicles_listings

    def map_raw_listing_to_vehicle(self, listing: dict) -> VehicleListing:
        dealer_info = listing.get("dealer", {})
        build_info = listing.get("build", {})
        media_info = listing.get("media", {})

        return VehicleListing(
            vin=listing.get("vin"),
            heading=listing.get("heading"),
            price=listing.get("price"),
            miles=listing.get("miles"),
            msrp=listing.get("msrp"),
            vdp_url=listing.get("vdp_url"),
            photo_links=media_info.get("photo_links", []),
            dealer=DealerInfo(
                website=dealer_info.get("website"),
                name=dealer_info.get("name"),
                phone=dealer_info.get("phone"),
                seller_email=dealer_info.get("seller_email")
            ),
            build=BuildInfo(
                year=build_info.get("year"),
                vehicle_type=build_info.get("vehicle_type"),
                transmission=build_info.get("transmission"),
                drivetrain=build_info.get("drivetrain"),
                engine=build_info.get("engine"),
                engine_size=build_info.get("engine_size"),
                doors=build_info.get("doors"),
                cylinders=build_info.get("cylinders"),
                made_in=build_info.get("made_in"),
                std_seating=build_info.get("std_seating"),
                highway_mpg=build_info.get("highway_mpg"),
                city_mpg=build_info.get("city_mpg"),
            ),
            dist=listing.get("dist")
        )
