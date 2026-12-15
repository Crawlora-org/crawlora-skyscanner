from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelSkyscannerSavingsGeneratorSettingsResponseDoc = TypedDict('ModelSkyscannerSavingsGeneratorSettingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerSavingsGeneratorSettingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerSavingsGeneratorSettingsResponse = TypedDict('ModelSkyscannerSavingsGeneratorSettingsResponse', {
    'fetched_at': NotRequired[str],
    'locale': NotRequired[str],
    'payload': NotRequired[dict[str, Any]],
}, total=False)

ModelSkyscannerSavingsGeneratorOptionsResponseDoc = TypedDict('ModelSkyscannerSavingsGeneratorOptionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerSavingsGeneratorOptionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerSavingsGeneratorOptionsResponse = TypedDict('ModelSkyscannerSavingsGeneratorOptionsResponse', {
    'currency': NotRequired[str],
    'fetched_at': NotRequired[str],
    'locale': NotRequired[str],
    'payload': NotRequired[list[dict[str, Any]]],
}, total=False)

ModelSkyscannerSavingsGeneratorInsightsResponseDoc = TypedDict('ModelSkyscannerSavingsGeneratorInsightsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerSavingsGeneratorInsightsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerSavingsGeneratorInsightsResponse = TypedDict('ModelSkyscannerSavingsGeneratorInsightsResponse', {
    'currency': NotRequired[str],
    'destination': NotRequired[str],
    'fetched_at': NotRequired[str],
    'locale': NotRequired[str],
    'month': NotRequired[str],
    'origin': NotRequired[str],
    'payload': NotRequired[dict[str, Any]],
}, total=False)

ModelSkyscannerSavingsGeneratorDestinationsResponseDoc = TypedDict('ModelSkyscannerSavingsGeneratorDestinationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerSavingsGeneratorDestinationsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerSavingsGeneratorDestinationsResponse = TypedDict('ModelSkyscannerSavingsGeneratorDestinationsResponse', {
    'fetched_at': NotRequired[str],
    'locale': NotRequired[str],
    'month': NotRequired[str],
    'origin': NotRequired[str],
    'payload': NotRequired[list[dict[str, Any]]],
}, total=False)

ModelSkyscannerAutosuggestResponseDoc = TypedDict('ModelSkyscannerAutosuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerAutosuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerAutosuggestResponse = TypedDict('ModelSkyscannerAutosuggestResponse', {
    'extras': NotRequired[dict[str, Any]],
    'locale': NotRequired[str],
    'market': NotRequired[str],
    'places': NotRequired[list[ModelSkyscannerPlace]],
    'query': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSkyscannerPlace = TypedDict('ModelSkyscannerPlace', {
    'city_id': NotRequired[str],
    'city_name': NotRequired[str],
    'country_id': NotRequired[str],
    'country_name': NotRequired[str],
    'entity_id': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'iata': NotRequired[str],
    'label': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'name': NotRequired[str],
    'nearest_airport': NotRequired[ModelSkyscannerNearbyPlace],
    'parent_entity_id': NotRequired[str],
    'region_id': NotRequired[str],
    'sky_id': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelSkyscannerNearbyPlace = TypedDict('ModelSkyscannerNearbyPlace', {
    'city_id': NotRequired[str],
    'distance': NotRequired[float],
    'distance_unit': NotRequired[str],
    'entity_id': NotRequired[str],
    'name': NotRequired[str],
    'sky_id': NotRequired[str],
}, total=False)

ModelSkyscannerPlaceEntitiesResponseDoc = TypedDict('ModelSkyscannerPlaceEntitiesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerPlaceEntitiesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerPlaceEntitiesResponse = TypedDict('ModelSkyscannerPlaceEntitiesResponse', {
    'entities': NotRequired[list[ModelSkyscannerPlaceEntity]],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'locale': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSkyscannerPlaceEntity = TypedDict('ModelSkyscannerPlaceEntity', {
    'country_code': NotRequired[str],
    'entity_id': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'literals': NotRequired[ModelSkyscannerPlaceLiterals],
    'type': NotRequired[str],
}, total=False)

ModelSkyscannerPlaceLiterals = TypedDict('ModelSkyscannerPlaceLiterals', {
    'alternate': NotRequired[list[ModelSkyscannerPlaceLiteral]],
    'canonical': NotRequired[list[ModelSkyscannerPlaceLiteral]],
}, total=False)

ModelSkyscannerPlaceLiteral = TypedDict('ModelSkyscannerPlaceLiteral', {
    'locale': NotRequired[str],
    'names': NotRequired[list[str]],
}, total=False)

ModelSkyscannerMarketsResponseDoc = TypedDict('ModelSkyscannerMarketsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerMarketsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerMarketsResponse = TypedDict('ModelSkyscannerMarketsResponse', {
    'extras': NotRequired[dict[str, Any]],
    'locale': NotRequired[str],
    'markets': NotRequired[list[ModelSkyscannerMarket]],
    'total': NotRequired[int],
}, total=False)

ModelSkyscannerMarket = TypedDict('ModelSkyscannerMarket', {
    'code': NotRequired[str],
    'default_currency': NotRequired[str],
    'default_locale': NotRequired[str],
    'dialling_code': NotRequired[str],
    'distance_unit': NotRequired[str],
    'domain': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'has_dedicated_domain': NotRequired[bool],
    'is_pre_release': NotRequired[bool],
    'main_market_for_default_locale': NotRequired[bool],
    'name': NotRequired[str],
    'native_name': NotRequired[str],
    'secondary_locales': NotRequired[list[str]],
}, total=False)

ModelSkyscannerLocalesResponseDoc = TypedDict('ModelSkyscannerLocalesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerLocalesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerLocalesResponse = TypedDict('ModelSkyscannerLocalesResponse', {
    'extras': NotRequired[dict[str, Any]],
    'locales': NotRequired[list[ModelSkyscannerLocale]],
    'total': NotRequired[int],
}, total=False)

ModelSkyscannerLocale = TypedDict('ModelSkyscannerLocale', {
    'character_set': NotRequired[str],
    'code': NotRequired[str],
    'default_currency': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fallback_locales': NotRequired[list[str]],
    'is_pre_release': NotRequired[bool],
    'native_name': NotRequired[str],
    'native_short_name': NotRequired[str],
    'right_to_left': NotRequired[bool],
    'supported_on_app': NotRequired[bool],
    'supported_on_web': NotRequired[bool],
}, total=False)

ModelSkyscannerHotelSearchResponseDoc = TypedDict('ModelSkyscannerHotelSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerHotelSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerHotelSearchResponse = TypedDict('ModelSkyscannerHotelSearchResponse', {
    'complete': NotRequired[bool],
    'completion_percentage': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'filters': NotRequired[dict[str, Any]],
    'hotels': NotRequired[list[ModelSkyscannerHotel]],
    'inbound_total': NotRequired[int],
    'limit': NotRequired[int],
    'map': NotRequired[dict[str, Any]],
    'median_min_price': NotRequired[float],
    'neighbourhoods': NotRequired[dict[str, Any]],
    'offset': NotRequired[int],
    'open_text_summaries': NotRequired[dict[str, Any]],
    'partners': NotRequired[list[ModelSkyscannerHotelPartner]],
    'pois': NotRequired[dict[str, Any]],
    'polls': NotRequired[int],
    'price_type': NotRequired[str],
    'query': NotRequired[ModelSkyscannerHotelSearchQuery],
    'search_id': NotRequired[str],
    'search_summary': NotRequired[dict[str, Any]],
    'search_target': NotRequired[dict[str, Any]],
    'sorts': NotRequired[list[ModelSkyscannerHotelSort]],
    'tax_and_fee_policy': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSkyscannerHotelSort = TypedDict('ModelSkyscannerHotelSort', {
    'label': NotRequired[str],
    'selected': NotRequired[bool],
    'sort': NotRequired[str],
    'upstream': NotRequired[str],
}, total=False)

ModelSkyscannerHotelSearchQuery = TypedDict('ModelSkyscannerHotelSearchQuery', {
    'adults': NotRequired[int],
    'checkin': NotRequired[str],
    'checkout': NotRequired[str],
    'child_ages': NotRequired[list[int]],
    'currency': NotRequired[str],
    'entity_id': NotRequired[str],
    'filters': NotRequired[dict[str, Any]],
    'locale': NotRequired[str],
    'market': NotRequired[str],
    'price_type': NotRequired[str],
    'rooms': NotRequired[int],
    'sort': NotRequired[str],
}, total=False)

ModelSkyscannerHotelPartner = TypedDict('ModelSkyscannerHotelPartner', {
    'circle_logo': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'logo': NotRequired[str],
    'name': NotRequired[str],
    'small_logo': NotRequired[str],
}, total=False)

ModelSkyscannerHotel = TypedDict('ModelSkyscannerHotel', {
    'accommodation_specs': NotRequired[dict[str, Any]],
    'accommodation_type': NotRequired[str],
    'accommodation_type_label': NotRequired[str],
    'ai_label': NotRequired[str],
    'cheapest_price': NotRequired[dict[str, Any]],
    'debug_info': NotRequired[str],
    'details_url': NotRequired[str],
    'distance': NotRequired[dict[str, Any]],
    'extras': NotRequired[dict[str, Any]],
    'highlight_amenities': NotRequired[dict[str, Any]],
    'hotel_context_token': NotRequired[str],
    'hotel_labels': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'images': NotRequired[list[str]],
    'inbound': NotRequired[bool],
    'llm_summary': NotRequired[dict[str, Any]],
    'location': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'partner_offers': NotRequired[list[ModelSkyscannerHotelPartnerOffer]],
    'partner_price_status': NotRequired[str],
    'pivot': NotRequired[bool],
    'price_band': NotRequired[dict[str, Any]],
    'price_per_night': NotRequired[float],
    'price_total': NotRequired[float],
    'review_summary': NotRequired[dict[str, Any]],
    'stars': NotRequired[int],
    'stars_label': NotRequired[str],
    'upsorted': NotRequired[bool],
}, total=False)

ModelSkyscannerHotelPartnerOffer = TypedDict('ModelSkyscannerHotelPartnerOffer', {
    'extras': NotRequired[dict[str, Any]],
    'offers': NotRequired[list[ModelSkyscannerHotelOffer]],
    'partner': NotRequired[ModelSkyscannerHotelPartner],
}, total=False)

ModelSkyscannerHotelOffer = TypedDict('ModelSkyscannerHotelOffer', {
    'extras': NotRequired[dict[str, Any]],
    'features': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'offer_price': NotRequired[dict[str, Any]],
    'official_partner': NotRequired[bool],
    'original_room_name': NotRequired[str],
    'partner': NotRequired[ModelSkyscannerHotelPartner],
    'partner_ranking': NotRequired[int],
    'price': NotRequired[dict[str, Any]],
    'price_insights': NotRequired[dict[str, Any]],
    'price_per_night': NotRequired[float],
    'price_total': NotRequired[float],
    'room_global_id': NotRequired[str],
    'room_name': NotRequired[str],
    'room_name_dimensions': NotRequired[dict[str, Any]],
    'room_type': NotRequired[str],
    'show_partner_logo': NotRequired[bool],
    'tags': NotRequired[dict[str, Any]],
    'url': NotRequired[str],
}, total=False)

ModelSkyscannerHotelReviewsResponseDoc = TypedDict('ModelSkyscannerHotelReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerHotelReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerHotelReviewsResponse = TypedDict('ModelSkyscannerHotelReviewsResponse', {
    'available_reviews': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'filter_groups': NotRequired[dict[str, Any]],
    'filters': NotRequired[dict[str, Any]],
    'hotel_id': NotRequired[str],
    'limit': NotRequired[int],
    'locale': NotRequired[str],
    'offset': NotRequired[int],
    'partners': NotRequired[list[ModelSkyscannerHotelPartner]],
    'review_detail_link': NotRequired[str],
    'reviews': NotRequired[list[ModelSkyscannerHotelReview]],
    'sort': NotRequired[str],
    'sorts': NotRequired[dict[str, Any]],
    'total_pages': NotRequired[int],
    'total_reviews': NotRequired[int],
}, total=False)

ModelSkyscannerHotelReview = TypedDict('ModelSkyscannerHotelReview', {
    'country': NotRequired[dict[str, Any]],
    'extras': NotRequired[dict[str, Any]],
    'guest_type': NotRequired[str],
    'images': NotRequired[dict[str, Any]],
    'locale': NotRequired[str],
    'logo': NotRequired[str],
    'partner': NotRequired[ModelSkyscannerHotelPartner],
    'partner_review_id': NotRequired[str],
    'rating': NotRequired[float],
    'replies': NotRequired[dict[str, Any]],
    'review': NotRequired[str],
    'review_date': NotRequired[str],
    'stay_date': NotRequired[str],
    'title': NotRequired[str],
    'translated': NotRequired[bool],
    'translation_type': NotRequired[str],
}, total=False)

ModelSkyscannerHotelPricesResponseDoc = TypedDict('ModelSkyscannerHotelPricesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerHotelPricesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerHotelPricesResponse = TypedDict('ModelSkyscannerHotelPricesResponse', {
    'complete': NotRequired[bool],
    'currency': NotRequired[str],
    'details_url': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'filtered': NotRequired[bool],
    'filters': NotRequired[dict[str, Any]],
    'hotel_context_token': NotRequired[str],
    'hotel_id': NotRequired[str],
    'min_total_price': NotRequired[float],
    'offer_groups': NotRequired[dict[str, Any]],
    'offers': NotRequired[list[ModelSkyscannerHotelOffer]],
    'partner_offers': NotRequired[list[ModelSkyscannerHotelPartnerOffer]],
    'policy_info': NotRequired[str],
    'polls': NotRequired[int],
    'price_type': NotRequired[str],
    'query': NotRequired[ModelSkyscannerHotelSearchQuery],
    'response_filters': NotRequired[dict[str, Any]],
    'room_filters': NotRequired[dict[str, Any]],
    'search_id': NotRequired[str],
    'tax_and_fee_policy': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSkyscannerHotelPriceInsightsResponseDoc = TypedDict('ModelSkyscannerHotelPriceInsightsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerHotelPriceInsightsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerHotelPriceInsightsResponse = TypedDict('ModelSkyscannerHotelPriceInsightsResponse', {
    'alternative_dates': NotRequired[list[ModelSkyscannerHotelAlternativeDate]],
    'baseline_price': NotRequired[float],
    'checkin': NotRequired[str],
    'checkout': NotRequired[str],
    'currency': NotRequired[str],
    'entity_id': NotRequired[str],
    'entity_type': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'locale': NotRequired[str],
    'market': NotRequired[str],
    'price_band': NotRequired[dict[str, Any]],
    'price_level': NotRequired[str],
    'price_level_insight': NotRequired[dict[str, Any]],
}, total=False)

ModelSkyscannerHotelAlternativeDate = TypedDict('ModelSkyscannerHotelAlternativeDate', {
    'checkin': NotRequired[str],
    'checkout': NotRequired[str],
    'label': NotRequired[str],
    'nightly_median_price': NotRequired[float],
    'optimal': NotRequired[bool],
}, total=False)

ModelSkyscannerHotelOptionsResponseDoc = TypedDict('ModelSkyscannerHotelOptionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerHotelOptionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerHotelOptionsResponse = TypedDict('ModelSkyscannerHotelOptionsResponse', {
    'confident_types': NotRequired[list[str]],
    'defaults': NotRequired[ModelSkyscannerDefaults],
    'discount_types': NotRequired[list[str]],
    'guest_ratings': NotRequired[list[str]],
    'hotel_sorts': NotRequired[list[str]],
    'insight_entity_types': NotRequired[list[str]],
    'limits': NotRequired[ModelSkyscannerHotelLimits],
    'per_search_filters': NotRequired[dict[str, str]],
    'price_filter_option_keys': NotRequired[list[str]],
    'price_levels': NotRequired[list[str]],
    'price_types': NotRequired[list[str]],
    'review_filter_types': NotRequired[list[str]],
    'review_guest_types': NotRequired[list[str]],
    'review_ratings': NotRequired[list[str]],
    'review_sorts': NotRequired[list[str]],
    'star_ratings': NotRequired[list[int]],
}, total=False)

ModelSkyscannerHotelLimits = TypedDict('ModelSkyscannerHotelLimits', {
    'default_adults': NotRequired[int],
    'default_page_limit': NotRequired[int],
    'default_rooms': NotRequired[int],
    'max_adults': NotRequired[int],
    'max_child_age': NotRequired[int],
    'max_children': NotRequired[int],
    'max_days_ahead': NotRequired[int],
    'max_reviews_limit': NotRequired[int],
    'max_rooms': NotRequired[int],
    'max_search_limit': NotRequired[int],
}, total=False)

ModelSkyscannerDefaults = TypedDict('ModelSkyscannerDefaults', {
    'currency': NotRequired[str],
    'locale': NotRequired[str],
    'market': NotRequired[str],
}, total=False)

ModelSkyscannerHotelNearbyPoisResponseDoc = TypedDict('ModelSkyscannerHotelNearbyPoisResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerHotelNearbyPoisResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerHotelNearbyPoisResponse = TypedDict('ModelSkyscannerHotelNearbyPoisResponse', {
    'city_id': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'hotel_id': NotRequired[str],
    'latitude': NotRequired[float],
    'locale': NotRequired[str],
    'longitude': NotRequired[float],
    'poi_id': NotRequired[str],
    'results': NotRequired[list[ModelSkyscannerHotelNearbyResults]],
    'scopes': NotRequired[list[str]],
    'total': NotRequired[int],
}, total=False)

ModelSkyscannerHotelNearbyResults = TypedDict('ModelSkyscannerHotelNearbyResults', {
    'extras': NotRequired[dict[str, Any]],
    'pois': NotRequired[list[ModelSkyscannerHotelNearbyPoi]],
    'scope': NotRequired[str],
}, total=False)

ModelSkyscannerHotelNearbyPoi = TypedDict('ModelSkyscannerHotelNearbyPoi', {
    'address': NotRequired[str],
    'distance_with_unit': NotRequired[str],
    'entity_id': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'images': NotRequired[list[dict[str, Any]]],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'name': NotRequired[str],
    'poi_type_name': NotRequired[str],
    'review_count': NotRequired[int],
    'review_score': NotRequired[float],
    'type': NotRequired[str],
}, total=False)

ModelSkyscannerHotelDetailsResponseDoc = TypedDict('ModelSkyscannerHotelDetailsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerHotelDetailsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerHotelDetailsResponse = TypedDict('ModelSkyscannerHotelDetailsResponse', {
    'accommodation_specs': NotRequired[dict[str, Any]],
    'accommodation_type': NotRequired[str],
    'amenities': NotRequired[dict[str, Any]],
    'chain_group': NotRequired[dict[str, Any]],
    'checkin_time': NotRequired[dict[str, Any]],
    'checkout_time': NotRequired[dict[str, Any]],
    'confident_review': NotRequired[str],
    'curation_infos': NotRequired[dict[str, Any]],
    'currency': NotRequired[str],
    'description': NotRequired[dict[str, Any]],
    'distance_reference': NotRequired[dict[str, Any]],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'gallery': NotRequired[dict[str, Any]],
    'hotel_id': NotRequired[str],
    'image_count': NotRequired[int],
    'llm_summary': NotRequired[dict[str, Any]],
    'locale': NotRequired[str],
    'location': NotRequired[dict[str, Any]],
    'market': NotRequired[str],
    'name': NotRequired[str],
    'policies': NotRequired[dict[str, Any]],
    'review_images': NotRequired[dict[str, Any]],
    'review_summary': NotRequired[dict[str, Any]],
    'stars': NotRequired[int],
    'stars_label': NotRequired[str],
}, total=False)

ModelSkyscannerHotelAutosuggestResponseDoc = TypedDict('ModelSkyscannerHotelAutosuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerHotelAutosuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerHotelAutosuggestResponse = TypedDict('ModelSkyscannerHotelAutosuggestResponse', {
    'extras': NotRequired[dict[str, Any]],
    'locale': NotRequired[str],
    'market': NotRequired[str],
    'places': NotRequired[list[ModelSkyscannerHotelPlace]],
    'query': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSkyscannerHotelPlace = TypedDict('ModelSkyscannerHotelPlace', {
    'entity_id': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'hierarchy': NotRequired[str],
    'highlight_hierarchy': NotRequired[str],
    'highlight_name': NotRequired[str],
    'label': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'name': NotRequired[str],
    'pois': NotRequired[list[ModelSkyscannerHotelPlacePoi]],
    'score': NotRequired[float],
    'type': NotRequired[str],
}, total=False)

ModelSkyscannerHotelPlacePoi = TypedDict('ModelSkyscannerHotelPlacePoi', {
    'entity_id': NotRequired[str],
    'name': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelSkyscannerHomeFeedResponseDoc = TypedDict('ModelSkyscannerHomeFeedResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerHomeFeedResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerHomeFeedResponse = TypedDict('ModelSkyscannerHomeFeedResponse', {
    'components': NotRequired[list[ModelSkyscannerHomeFeedComponent]],
    'currency': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'guid': NotRequired[str],
    'locale': NotRequired[str],
    'market': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSkyscannerHomeFeedComponent = TypedDict('ModelSkyscannerHomeFeedComponent', {
    'component_id': NotRequired[str],
    'content': NotRequired[dict[str, Any]],
    'creative_id': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'placement_id': NotRequired[str],
    'priority': NotRequired[str],
    'tracking_id': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelSkyscannerFlightStatusResponseDoc = TypedDict('ModelSkyscannerFlightStatusResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerFlightStatusResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerFlightStatusResponse = TypedDict('ModelSkyscannerFlightStatusResponse', {
    'carrier_code': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'flight_number': NotRequired[str],
    'flights': NotRequired[list[ModelSkyscannerFlightStatus]],
    'locale': NotRequired[str],
    'no_results': NotRequired[bool],
    'numeric_part': NotRequired[str],
    'title': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSkyscannerFlightStatus = TypedDict('ModelSkyscannerFlightStatus', {
    'actual_arrival': NotRequired[str],
    'actual_departure': NotRequired[str],
    'aircraft_type': NotRequired[str],
    'airline_id': NotRequired[str],
    'airline_name': NotRequired[str],
    'arrival_airport_code': NotRequired[str],
    'arrival_airport_name': NotRequired[str],
    'arrival_gate': NotRequired[str],
    'arrival_terminal': NotRequired[str],
    'baggage_belt': NotRequired[str],
    'boarding_gate': NotRequired[str],
    'check_in_counter': NotRequired[str],
    'codeshares': NotRequired[list[ModelSkyscannerFlightStatusCodeshare]],
    'departure_airport_code': NotRequired[str],
    'departure_airport_name': NotRequired[str],
    'departure_terminal': NotRequired[str],
    'estimated_arrival': NotRequired[str],
    'estimated_departure': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'flight_number': NotRequired[str],
    'flight_type': NotRequired[str],
    'is_diverted': NotRequired[bool],
    'local_times': NotRequired[ModelSkyscannerFlightStatusLocalTimes],
    'operating_flight_number': NotRequired[str],
    'schedule_instance_key': NotRequired[str],
    'scheduled_arrival': NotRequired[str],
    'scheduled_arrival_airport_code': NotRequired[str],
    'scheduled_arrival_airport_name': NotRequired[str],
    'scheduled_departure': NotRequired[str],
    'secondary_flight_number': NotRequired[str],
    'status': NotRequired[str],
    'updated_at': NotRequired[str],
}, total=False)

ModelSkyscannerFlightStatusLocalTimes = TypedDict('ModelSkyscannerFlightStatusLocalTimes', {
    'actual_arrival': NotRequired[str],
    'actual_departure': NotRequired[str],
    'estimated_arrival': NotRequired[str],
    'estimated_departure': NotRequired[str],
    'scheduled_arrival': NotRequired[str],
    'scheduled_departure': NotRequired[str],
}, total=False)

ModelSkyscannerFlightStatusCodeshare = TypedDict('ModelSkyscannerFlightStatusCodeshare', {
    'airline_id': NotRequired[str],
    'airline_name': NotRequired[str],
    'flight_number': NotRequired[str],
}, total=False)

ModelSkyscannerFlightSearchResponseDoc = TypedDict('ModelSkyscannerFlightSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerFlightSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerFlightSearchResponse = TypedDict('ModelSkyscannerFlightSearchResponse', {
    'agents': NotRequired[list[ModelSkyscannerAgent]],
    'complete': NotRequired[bool],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'filter_stats': NotRequired[ModelSkyscannerFilterStats],
    'filtered_total': NotRequired[int],
    'itineraries': NotRequired[list[ModelSkyscannerItinerary]],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'polls': NotRequired[int],
    'query': NotRequired[ModelSkyscannerFlightQuery],
    'total_results': NotRequired[int],
}, total=False)

ModelSkyscannerFlightQuery = TypedDict('ModelSkyscannerFlightQuery', {
    'adults': NotRequired[int],
    'bags': NotRequired[list[str]],
    'cabin_class': NotRequired[str],
    'child_ages': NotRequired[list[int]],
    'currency': NotRequired[str],
    'legs': NotRequired[list[ModelSkyscannerQueryLeg]],
    'locale': NotRequired[str],
    'market': NotRequired[str],
    'sort': NotRequired[str],
    'trip_type': NotRequired[str],
}, total=False)

ModelSkyscannerQueryLeg = TypedDict('ModelSkyscannerQueryLeg', {
    'date': NotRequired[str],
    'destination': NotRequired[str],
    'origin': NotRequired[str],
}, total=False)

ModelSkyscannerItinerary = TypedDict('ModelSkyscannerItinerary', {
    'emissions': NotRequired[ModelSkyscannerEmissions],
    'extras': NotRequired[dict[str, Any]],
    'fare_policy': NotRequired[ModelSkyscannerFarePolicy],
    'id': NotRequired[str],
    'legs': NotRequired[list[ModelSkyscannerLeg]],
    'price': NotRequired[float],
    'price_formatted': NotRequired[str],
    'pricing_options': NotRequired[list[ModelSkyscannerPricingOption]],
    'protected_self_transfer': NotRequired[bool],
    'score': NotRequired[float],
    'self_transfer': NotRequired[bool],
    'tags': NotRequired[list[str]],
}, total=False)

ModelSkyscannerPricingOption = TypedDict('ModelSkyscannerPricingOption', {
    'agent_ids': NotRequired[list[str]],
    'agent_names': NotRequired[list[str]],
    'booking_type': NotRequired[str],
    'booking_url': NotRequired[str],
    'price': NotRequired[float],
}, total=False)

ModelSkyscannerLeg = TypedDict('ModelSkyscannerLeg', {
    'arrival': NotRequired[str],
    'day_change': NotRequired[int],
    'departure': NotRequired[str],
    'destination': NotRequired[ModelSkyscannerLegPlace],
    'duration_minutes': NotRequired[int],
    'id': NotRequired[str],
    'marketing_carriers': NotRequired[list[ModelSkyscannerCarrier]],
    'operating_carriers': NotRequired[list[ModelSkyscannerCarrier]],
    'operation_type': NotRequired[str],
    'origin': NotRequired[ModelSkyscannerLegPlace],
    'segments': NotRequired[list[ModelSkyscannerSegment]],
    'stop_count': NotRequired[int],
}, total=False)

ModelSkyscannerSegment = TypedDict('ModelSkyscannerSegment', {
    'arrival': NotRequired[str],
    'departure': NotRequired[str],
    'destination': NotRequired[ModelSkyscannerSegmentPlace],
    'duration_minutes': NotRequired[int],
    'flight_number': NotRequired[str],
    'id': NotRequired[str],
    'marketing_carrier': NotRequired[ModelSkyscannerCarrier],
    'operating_carrier': NotRequired[ModelSkyscannerCarrier],
    'origin': NotRequired[ModelSkyscannerSegmentPlace],
    'transport_mode': NotRequired[str],
}, total=False)

ModelSkyscannerSegmentPlace = TypedDict('ModelSkyscannerSegmentPlace', {
    'city_entity_id': NotRequired[str],
    'city_name': NotRequired[str],
    'code': NotRequired[str],
    'country': NotRequired[str],
    'country_id': NotRequired[str],
    'entity_id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelSkyscannerCarrier = TypedDict('ModelSkyscannerCarrier', {
    'alliance_id': NotRequired[int],
    'alternate_id': NotRequired[str],
    'code': NotRequired[str],
    'id': NotRequired[int],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelSkyscannerLegPlace = TypedDict('ModelSkyscannerLegPlace', {
    'city': NotRequired[str],
    'code': NotRequired[str],
    'country': NotRequired[str],
    'entity_id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelSkyscannerFarePolicy = TypedDict('ModelSkyscannerFarePolicy', {
    'cancellation_allowed': NotRequired[bool],
    'change_allowed': NotRequired[bool],
    'partially_changeable': NotRequired[bool],
    'partially_refundable': NotRequired[bool],
}, total=False)

ModelSkyscannerEmissions = TypedDict('ModelSkyscannerEmissions', {
    'delta_percent': NotRequired[float],
    'kg': NotRequired[float],
    'level': NotRequired[str],
    'typical_kg': NotRequired[float],
}, total=False)

ModelSkyscannerFilterStats = TypedDict('ModelSkyscannerFilterStats', {
    'airports': NotRequired[list[ModelSkyscannerCityAirports]],
    'alliances': NotRequired[list[ModelSkyscannerAlliance]],
    'carriers': NotRequired[list[ModelSkyscannerCarrierStat]],
    'duration_max': NotRequired[int],
    'duration_min': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'layover_airports': NotRequired[list[ModelSkyscannerLayoverAirport]],
    'layover_max': NotRequired[int],
    'layover_min': NotRequired[int],
    'stops': NotRequired[list[ModelSkyscannerStopPrice]],
}, total=False)

ModelSkyscannerStopPrice = TypedDict('ModelSkyscannerStopPrice', {
    'available': NotRequired[bool],
    'min_price': NotRequired[float],
    'price_formatted': NotRequired[str],
    'stops': NotRequired[str],
}, total=False)

ModelSkyscannerLayoverAirport = TypedDict('ModelSkyscannerLayoverAirport', {
    'code': NotRequired[str],
    'entity_id': NotRequired[str],
    'min_price': NotRequired[float],
    'name': NotRequired[str],
}, total=False)

ModelSkyscannerCarrierStat = TypedDict('ModelSkyscannerCarrierStat', {
    'alliance_id': NotRequired[int],
    'alternate_id': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'logo_url': NotRequired[str],
    'min_price': NotRequired[float],
    'name': NotRequired[str],
}, total=False)

ModelSkyscannerAlliance = TypedDict('ModelSkyscannerAlliance', {
    'id': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelSkyscannerCityAirports = TypedDict('ModelSkyscannerCityAirports', {
    'airports': NotRequired[list[ModelSkyscannerLayoverAirport]],
    'city': NotRequired[str],
}, total=False)

ModelSkyscannerAgent = TypedDict('ModelSkyscannerAgent', {
    'extras': NotRequired[dict[str, Any]],
    'feedback_count': NotRequired[int],
    'id': NotRequired[str],
    'is_carrier': NotRequired[bool],
    'name': NotRequired[str],
    'rating': NotRequired[float],
}, total=False)

ModelSkyscannerMonthCalendarResponseDoc = TypedDict('ModelSkyscannerMonthCalendarResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerMonthCalendarResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerMonthCalendarResponse = TypedDict('ModelSkyscannerMonthCalendarResponse', {
    'currency': NotRequired[str],
    'destination': NotRequired[str],
    'direct_only': NotRequired[bool],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'locale': NotRequired[str],
    'market': NotRequired[str],
    'months': NotRequired[list[ModelSkyscannerCalendarMonth]],
    'origin': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSkyscannerCalendarMonth = TypedDict('ModelSkyscannerCalendarMonth', {
    'category': NotRequired[str],
    'currency': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'month': NotRequired[str],
    'price': NotRequired[float],
}, total=False)

ModelSkyscannerPriceCalendarExploreResponseDoc = TypedDict('ModelSkyscannerPriceCalendarExploreResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerPriceCalendarExploreResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerPriceCalendarExploreResponse = TypedDict('ModelSkyscannerPriceCalendarExploreResponse', {
    'cheapest': NotRequired[ModelSkyscannerExplorePriceDay],
    'currency': NotRequired[str],
    'days': NotRequired[list[ModelSkyscannerExplorePriceDay]],
    'destination': NotRequired[str],
    'direct_only': NotRequired[bool],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'fixed_departure': NotRequired[bool],
    'market': NotRequired[str],
    'origin': NotRequired[str],
    'start_date': NotRequired[str],
    'total': NotRequired[int],
    'trip_type': NotRequired[str],
}, total=False)

ModelSkyscannerExplorePriceDay = TypedDict('ModelSkyscannerExplorePriceDay', {
    'category': NotRequired[str],
    'currency': NotRequired[str],
    'date': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'price': NotRequired[float],
}, total=False)

ModelSkyscannerPriceCalendarResponseDoc = TypedDict('ModelSkyscannerPriceCalendarResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerPriceCalendarResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerPriceCalendarResponse = TypedDict('ModelSkyscannerPriceCalendarResponse', {
    'cheapest': NotRequired[ModelSkyscannerCalendarDay],
    'currency': NotRequired[str],
    'days': NotRequired[list[ModelSkyscannerCalendarDay]],
    'destination': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'groups': NotRequired[list[ModelSkyscannerPriceGroup]],
    'locale': NotRequired[str],
    'market': NotRequired[str],
    'origin': NotRequired[str],
    'return_price': NotRequired[dict[str, Any]],
    'total': NotRequired[int],
}, total=False)

ModelSkyscannerPriceGroup = TypedDict('ModelSkyscannerPriceGroup', {
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'label': NotRequired[str],
}, total=False)

ModelSkyscannerCalendarDay = TypedDict('ModelSkyscannerCalendarDay', {
    'date': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'group': NotRequired[str],
    'price': NotRequired[float],
}, total=False)

ModelSkyscannerOptionsResponseDoc = TypedDict('ModelSkyscannerOptionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerOptionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerOptionsResponse = TypedDict('ModelSkyscannerOptionsResponse', {
    'bags': NotRequired[list[str]],
    'cabin_classes': NotRequired[list[str]],
    'defaults': NotRequired[ModelSkyscannerDefaults],
    'emission_levels': NotRequired[list[str]],
    'explore_buckets': NotRequired[list[str]],
    'explore_date_formats': NotRequired[list[str]],
    'explore_price_trip_types': NotRequired[list[str]],
    'limits': NotRequired[ModelSkyscannerLimits],
    'month_price_categories': NotRequired[list[str]],
    'place_types': NotRequired[list[str]],
    'price_groups': NotRequired[list[str]],
    'sorts': NotRequired[list[str]],
    'stops': NotRequired[list[str]],
}, total=False)

ModelSkyscannerLimits = TypedDict('ModelSkyscannerLimits', {
    'max_adults': NotRequired[int],
    'max_child_age': NotRequired[int],
    'max_children': NotRequired[int],
    'max_legs': NotRequired[int],
    'max_page_size': NotRequired[int],
}, total=False)

ModelSkyscannerExploreResponseDoc = TypedDict('ModelSkyscannerExploreResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerExploreResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerExploreResponse = TypedDict('ModelSkyscannerExploreResponse', {
    'bucket': NotRequired[str],
    'buckets': NotRequired[list[ModelSkyscannerExploreBucket]],
    'currency': NotRequired[str],
    'depart': NotRequired[str],
    'destination': NotRequired[str],
    'destinations': NotRequired[list[ModelSkyscannerExploreDestination]],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'locale': NotRequired[str],
    'market': NotRequired[str],
    'offset': NotRequired[int],
    'origin': NotRequired[str],
    'return': NotRequired[str],
    'total': NotRequired[int],
    'view': NotRequired[str],
}, total=False)

ModelSkyscannerExploreDestination = TypedDict('ModelSkyscannerExploreDestination', {
    'buckets': NotRequired[list[str]],
    'cheapest_is_direct': NotRequired[bool],
    'cheapest_price': NotRequired[float],
    'cheapest_price_formatted': NotRequired[str],
    'continent_code': NotRequired[str],
    'continent_name': NotRequired[str],
    'direct_flights_available': NotRequired[bool],
    'direct_price': NotRequired[float],
    'direct_price_formatted': NotRequired[str],
    'entity_id': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'hotel_price_formatted': NotRequired[str],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'sky_code': NotRequired[str],
    'sponsored': NotRequired[bool],
    'type': NotRequired[str],
}, total=False)

ModelSkyscannerExploreBucket = TypedDict('ModelSkyscannerExploreBucket', {
    'category': NotRequired[str],
    'count': NotRequired[int],
    'id': NotRequired[str],
    'label': NotRequired[str],
}, total=False)

ModelSkyscannerFlightBoardResponseDoc = TypedDict('ModelSkyscannerFlightBoardResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerFlightBoardResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerFlightBoardResponse = TypedDict('ModelSkyscannerFlightBoardResponse', {
    'airport': NotRequired[ModelSkyscannerFlightBoardAirport],
    'direction': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'flights': NotRequired[list[ModelSkyscannerFlightBoardFlight]],
    'include_flight_tracker_urls': NotRequired[bool],
    'locale': NotRequired[str],
    'market': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSkyscannerFlightBoardFlight = TypedDict('ModelSkyscannerFlightBoardFlight', {
    'airline_id': NotRequired[str],
    'airline_name': NotRequired[str],
    'arrival_airport_code': NotRequired[str],
    'arrival_airport_name': NotRequired[str],
    'code_share': NotRequired[bool],
    'codeshares': NotRequired[list[ModelSkyscannerFlightBoardCodeshare]],
    'departure_airport_code': NotRequired[str],
    'departure_airport_name': NotRequired[str],
    'estimated_departure_time': NotRequired[str],
    'estimated_time': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'flight_number': NotRequired[str],
    'flight_tracker_url': NotRequired[str],
    'gate': NotRequired[str],
    'is_diverted': NotRequired[bool],
    'local_estimated_departure_time': NotRequired[str],
    'local_estimated_time': NotRequired[str],
    'local_scheduled_departure_time': NotRequired[str],
    'local_scheduled_time': NotRequired[str],
    'operating_flight_number': NotRequired[str],
    'schedule_instance_key': NotRequired[str],
    'scheduled_arrival_airport_code': NotRequired[str],
    'scheduled_arrival_airport_name': NotRequired[str],
    'scheduled_departure_time': NotRequired[str],
    'scheduled_time': NotRequired[str],
    'secondary_flight_number': NotRequired[str],
    'status': NotRequired[str],
    'terminal': NotRequired[str],
    'terminal_localised': NotRequired[str],
}, total=False)

ModelSkyscannerFlightBoardCodeshare = TypedDict('ModelSkyscannerFlightBoardCodeshare', {
    'airline_id': NotRequired[str],
    'airline_name': NotRequired[str],
    'flight_number': NotRequired[str],
}, total=False)

ModelSkyscannerFlightBoardAirport = TypedDict('ModelSkyscannerFlightBoardAirport', {
    'commercial': NotRequired[bool],
    'entity_id': NotRequired[str],
    'iata_code': NotRequired[str],
    'location': NotRequired[list[ModelSkyscannerFlightBoardPlace]],
    'name': NotRequired[str],
}, total=False)

ModelSkyscannerFlightBoardPlace = TypedDict('ModelSkyscannerFlightBoardPlace', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelSkyscannerDropsResponseDoc = TypedDict('ModelSkyscannerDropsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerDropsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerDropsResponse = TypedDict('ModelSkyscannerDropsResponse', {
    'adults': NotRequired[int],
    'children_ages': NotRequired[list[int]],
    'currency': NotRequired[str],
    'deals': NotRequired[list[ModelSkyscannerDropDeal]],
    'empty': NotRequired[ModelSkyscannerDropEmptyState],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'footer': NotRequired[str],
    'header': NotRequired[str],
    'locale': NotRequired[str],
    'market': NotRequired[str],
    'origin': NotRequired[str],
    'should_report_differences': NotRequired[bool],
    'sub_header': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSkyscannerDropEmptyState = TypedDict('ModelSkyscannerDropEmptyState', {
    'button_text': NotRequired[str],
    'description': NotRequired[str],
    'illustration_url': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelSkyscannerDropDeal = TypedDict('ModelSkyscannerDropDeal', {
    'acceptable_price': NotRequired[ModelSkyscannerDropMoney],
    'badge': NotRequired[str],
    'country': NotRequired[str],
    'dates': NotRequired[str],
    'destination': NotRequired[str],
    'display_legs': NotRequired[list[ModelSkyscannerDropLeg]],
    'drop_id': NotRequired[str],
    'duration': NotRequired[str],
    'expiry': NotRequired[ModelSkyscannerDropTime],
    'extras': NotRequired[dict[str, Any]],
    'image_url': NotRequired[str],
    'itinerary': NotRequired[ModelSkyscannerDropItinerary],
    'leg_contexts': NotRequired[list[ModelSkyscannerDropLegContext]],
    'previous_price': NotRequired[str],
    'price': NotRequired[str],
    'price_difference': NotRequired[ModelSkyscannerDropPriceDifference],
    'price_trailing': NotRequired[str],
    'summary': NotRequired[str],
    'tracking_parameters': NotRequired[dict[str, Any]],
}, total=False)

ModelSkyscannerDropPriceDifference = TypedDict('ModelSkyscannerDropPriceDifference', {
    'absolute_price_difference': NotRequired[ModelSkyscannerDropMoney],
    'current_price': NotRequired[ModelSkyscannerDropMoney],
    'percent_difference': NotRequired[float],
    'reference_price': NotRequired[ModelSkyscannerDropMoney],
}, total=False)

ModelSkyscannerDropMoney = TypedDict('ModelSkyscannerDropMoney', {
    'amount': NotRequired[float],
    'currency_code': NotRequired[str],
    'raw_amount': NotRequired[str],
    'unit': NotRequired[str],
}, total=False)

ModelSkyscannerDropLegContext = TypedDict('ModelSkyscannerDropLegContext', {
    'departure_date_time': NotRequired[ModelSkyscannerDropTime],
    'destination_parent_entity_id': NotRequired[str],
    'leg_index': NotRequired[int],
    'origin_parent_entity_id': NotRequired[str],
    'stop_count': NotRequired[int],
}, total=False)

ModelSkyscannerDropTime = TypedDict('ModelSkyscannerDropTime', {
    'day': NotRequired[int],
    'hour': NotRequired[int],
    'local': NotRequired[str],
    'minute': NotRequired[int],
    'month': NotRequired[int],
    'timezone': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelSkyscannerDropItinerary = TypedDict('ModelSkyscannerDropItinerary', {
    'context': NotRequired[ModelSkyscannerDropItineraryContext],
    'itinerary_id': NotRequired[str],
}, total=False)

ModelSkyscannerDropItineraryContext = TypedDict('ModelSkyscannerDropItineraryContext', {
    'cabin_class': NotRequired[str],
    'fare_attributes': NotRequired[ModelSkyscannerDropFareAttributes],
    'passenger_group': NotRequired[ModelSkyscannerDropPassengers],
    'returns': NotRequired[ModelSkyscannerDropReturns],
}, total=False)

ModelSkyscannerDropReturns = TypedDict('ModelSkyscannerDropReturns', {
    'legs': NotRequired[list[ModelSkyscannerDropItineraryLeg]],
    'nearby_alternatives': NotRequired[ModelSkyscannerDropNearbyAlternatives],
}, total=False)

ModelSkyscannerDropNearbyAlternatives = TypedDict('ModelSkyscannerDropNearbyAlternatives', {
    'destination': NotRequired[bool],
    'origin': NotRequired[bool],
}, total=False)

ModelSkyscannerDropItineraryLeg = TypedDict('ModelSkyscannerDropItineraryLeg', {
    'departure_date': NotRequired[ModelSkyscannerDropTime],
    'destination_entity_id': NotRequired[str],
    'leg_index': NotRequired[int],
    'origin_entity_id': NotRequired[str],
}, total=False)

ModelSkyscannerDropPassengers = TypedDict('ModelSkyscannerDropPassengers', {
    'adult_count': NotRequired[int],
    'non_adult_ages': NotRequired[list[int]],
}, total=False)

ModelSkyscannerDropFareAttributes = TypedDict('ModelSkyscannerDropFareAttributes', {
    'cabin_bag': NotRequired[bool],
    'checked_bag': NotRequired[bool],
}, total=False)

ModelSkyscannerDropLeg = TypedDict('ModelSkyscannerDropLeg', {
    'destination_airport_iata_code': NotRequired[str],
    'leg_index': NotRequired[int],
    'origin_airport_iata_code': NotRequired[str],
}, total=False)

ModelSkyscannerCurrenciesResponseDoc = TypedDict('ModelSkyscannerCurrenciesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerCurrenciesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerCurrenciesResponse = TypedDict('ModelSkyscannerCurrenciesResponse', {
    'currencies': NotRequired[list[ModelSkyscannerCurrency]],
    'extras': NotRequired[dict[str, Any]],
    'total': NotRequired[int],
}, total=False)

ModelSkyscannerCurrency = TypedDict('ModelSkyscannerCurrency', {
    'code': NotRequired[str],
    'decimal_digits': NotRequired[int],
    'decimal_separator': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'popular': NotRequired[bool],
    'positive_format': NotRequired[str],
    'secondary_symbol': NotRequired[str],
    'space_between_amount_and_symbol': NotRequired[bool],
    'symbol': NotRequired[str],
    'symbol_on_left': NotRequired[bool],
    'symbols': NotRequired[list[str]],
    'thousands_separator': NotRequired[str],
}, total=False)

ModelSkyscannerCarHireCityDealsResponseDoc = TypedDict('ModelSkyscannerCarHireCityDealsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerCarHireCityDealsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerCarHireCityDealsResponse = TypedDict('ModelSkyscannerCarHireCityDealsResponse', {
    'cheapest_months': NotRequired[list[ModelSkyscannerCarHireMonth]],
    'components': NotRequired[dict[str, Any]],
    'currency': NotRequired[str],
    'deals': NotRequired[list[ModelSkyscannerCarHireDeal]],
    'entity_id': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fast_facts': NotRequired[list[ModelSkyscannerCarHireFact]],
    'fetched_at': NotRequired[str],
    'locale': NotRequired[str],
    'market': NotRequired[str],
    'pickup_locations': NotRequired[dict[str, Any]],
    'popular_cars': NotRequired[dict[str, Any]],
    'providers': NotRequired[list[ModelSkyscannerCarHireProvider]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSkyscannerCarHireProvider = TypedDict('ModelSkyscannerCarHireProvider', {
    'cheapest': NotRequired[float],
    'id': NotRequired[str],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'price': NotRequired[str],
    'rating': NotRequired[dict[str, Any]],
    'results_url': NotRequired[str],
}, total=False)

ModelSkyscannerCarHireFact = TypedDict('ModelSkyscannerCarHireFact', {
    'id': NotRequired[str],
    'label': NotRequired[str],
    'url': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelSkyscannerCarHireDeal = TypedDict('ModelSkyscannerCarHireDeal', {
    'badges': NotRequired[list[dict[str, Any]]],
    'car': NotRequired[str],
    'car_type': NotRequired[str],
    'class': NotRequired[str],
    'group_key': NotRequired[dict[str, Any]],
    'image_url': NotRequired[str],
    'indicative_price': NotRequired[float],
    'policies': NotRequired[list[dict[str, Any]]],
    'price': NotRequired[str],
    'price_leading': NotRequired[str],
    'price_trailing': NotRequired[str],
    'results_url': NotRequired[str],
    'supplier': NotRequired[str],
    'supplier_logo': NotRequired[str],
}, total=False)

ModelSkyscannerCarHireMonth = TypedDict('ModelSkyscannerCarHireMonth', {
    'formatted_price': NotRequired[str],
    'month': NotRequired[str],
    'month_name': NotRequired[str],
    'price': NotRequired[float],
    'results_url': NotRequired[str],
}, total=False)

ModelSkyscannerCarHireAutosuggestResponseDoc = TypedDict('ModelSkyscannerCarHireAutosuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerCarHireAutosuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerCarHireAutosuggestResponse = TypedDict('ModelSkyscannerCarHireAutosuggestResponse', {
    'extras': NotRequired[dict[str, Any]],
    'locale': NotRequired[str],
    'market': NotRequired[str],
    'places': NotRequired[list[ModelSkyscannerCarHirePlace]],
    'query': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSkyscannerCarHirePlace = TypedDict('ModelSkyscannerCarHirePlace', {
    'entity_id': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'hierarchy': NotRequired[str],
    'highlight_hierarchy': NotRequired[str],
    'highlight_name': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'name': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelSkyscannerCarHireAirportDealsResponseDoc = TypedDict('ModelSkyscannerCarHireAirportDealsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSkyscannerCarHireAirportDealsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSkyscannerCarHireAirportDealsResponse = TypedDict('ModelSkyscannerCarHireAirportDealsResponse', {
    'airport_code': NotRequired[str],
    'cheapest_months': NotRequired[list[ModelSkyscannerCarHireMonth]],
    'components': NotRequired[dict[str, Any]],
    'currency': NotRequired[str],
    'deals': NotRequired[list[ModelSkyscannerCarHireDeal]],
    'extras': NotRequired[dict[str, Any]],
    'fast_facts': NotRequired[list[ModelSkyscannerCarHireFact]],
    'fetched_at': NotRequired[str],
    'locale': NotRequired[str],
    'market': NotRequired[str],
    'pickup_locations': NotRequired[dict[str, Any]],
    'popular_cars': NotRequired[dict[str, Any]],
    'providers': NotRequired[list[ModelSkyscannerCarHireProvider]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

SkyscannerCarhireAirportDealsResponse = ModelSkyscannerCarHireAirportDealsResponseDoc
SkyscannerCarhireAirportDealsParams = TypedDict('SkyscannerCarhireAirportDealsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'airport_code': Required[str],
    'slug': Required[str],
}, total=False)

SkyscannerCarhireAutosuggestResponse = ModelSkyscannerCarHireAutosuggestResponseDoc
SkyscannerCarhireAutosuggestParams = TypedDict('SkyscannerCarhireAutosuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

SkyscannerCarhireCityDealsResponse = ModelSkyscannerCarHireCityDealsResponseDoc
SkyscannerCarhireCityDealsParams = TypedDict('SkyscannerCarhireCityDealsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'entity_id': Required[str],
    'slug': NotRequired[str],
}, total=False)

SkyscannerCurrenciesResponse = ModelSkyscannerCurrenciesResponseDoc
SkyscannerCurrenciesParams = TypedDict('SkyscannerCurrenciesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SkyscannerDropsResponse = ModelSkyscannerDropsResponseDoc
SkyscannerDropsParams = TypedDict('SkyscannerDropsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'origin': Required[str],
    'adults': NotRequired[Literal[1, 2, 3, 4, 5, 6, 7, 8]],
    'children_ages': NotRequired[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerFlightBoardResponse = ModelSkyscannerFlightBoardResponseDoc
SkyscannerFlightBoardParams = TypedDict('SkyscannerFlightBoardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'airport': Required[str],
    'direction': Required[Literal['arrivals', 'departures']],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'include_flight_tracker_urls': NotRequired[bool],
}, total=False)

SkyscannerFlightsExploreResponse = ModelSkyscannerExploreResponseDoc
SkyscannerFlightsExploreParams = TypedDict('SkyscannerFlightsExploreParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'origin': Required[str],
    'destination': NotRequired[str],
    'depart': NotRequired[str],
    'return': NotRequired[str],
    'adults': NotRequired[int],
    'child_ages': NotRequired[str],
    'cabin_class': NotRequired[Literal['economy', 'premium_economy', 'business', 'first']],
    'bucket': NotRequired[Literal['CHEAPEST_FLIGHTS', 'DIRECT', 'POPULAR', 'UNDERRATED_DESTINATIONS', 'BEACH', 'ART_AND_CULTURE', 'GREAT_FOOD', 'OUTDOOR_ADVENTURES', 'NIGHTLIFE_AND_ENTERTAINMENT']],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

SkyscannerFlightsOptionsResponse = ModelSkyscannerOptionsResponseDoc
SkyscannerFlightsOptionsParams = TypedDict('SkyscannerFlightsOptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SkyscannerFlightsPriceCalendarResponse = ModelSkyscannerPriceCalendarResponseDoc
SkyscannerFlightsPriceCalendarParams = TypedDict('SkyscannerFlightsPriceCalendarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'origin': Required[str],
    'destination': Required[str],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerFlightsPriceCalendarExploreResponse = ModelSkyscannerPriceCalendarExploreResponseDoc
SkyscannerFlightsPriceCalendarExploreParams = TypedDict('SkyscannerFlightsPriceCalendarExploreParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'origin': Required[str],
    'destination': Required[str],
    'start_date': NotRequired[str],
    'trip_type': NotRequired[Literal['return', 'one_way']],
    'fixed_departure': NotRequired[bool],
    'direct_only': NotRequired[bool],
    'market': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerFlightsPriceCalendarMonthsResponse = ModelSkyscannerMonthCalendarResponseDoc
SkyscannerFlightsPriceCalendarMonthsParams = TypedDict('SkyscannerFlightsPriceCalendarMonthsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'origin': Required[str],
    'destination': Required[str],
    'direct_only': NotRequired[bool],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerFlightsSearchResponse = ModelSkyscannerFlightSearchResponseDoc
SkyscannerFlightsSearchParams = TypedDict('SkyscannerFlightsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'origin': NotRequired[str],
    'destination': NotRequired[str],
    'depart_date': NotRequired[str],
    'return_date': NotRequired[str],
    'legs': NotRequired[str],
    'adults': NotRequired[int],
    'child_ages': NotRequired[str],
    'cabin_class': NotRequired[Literal['economy', 'premium_economy', 'business', 'first']],
    'nearby_origin_airports': NotRequired[bool],
    'nearby_destination_airports': NotRequired[bool],
    'bags': NotRequired[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
    'sort': NotRequired[Literal['best', 'cheapest', 'fastest', 'departure_outbound_asc', 'departure_inbound_asc']],
    'stops': NotRequired[str],
    'airlines': NotRequired[str],
    'alliances': NotRequired[str],
    'max_duration': NotRequired[int],
    'outbound_departure': NotRequired[str],
    'inbound_departure': NotRequired[str],
    'layover_airports': NotRequired[str],
    'max_layover': NotRequired[int],
    'greener_only': NotRequired[bool],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

SkyscannerFlightStatusResponse = ModelSkyscannerFlightStatusResponseDoc
SkyscannerFlightStatusParams = TypedDict('SkyscannerFlightStatusParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'flight_number': Required[str],
}, total=False)

SkyscannerHomeFeedResponse = ModelSkyscannerHomeFeedResponseDoc
SkyscannerHomeFeedParams = TypedDict('SkyscannerHomeFeedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
    'last_origin': NotRequired[str],
    'last_destination': NotRequired[str],
    'personalised': NotRequired[bool],
    'sponsored_preview_id': NotRequired[str],
}, total=False)

SkyscannerHotelsAutosuggestResponse = ModelSkyscannerHotelAutosuggestResponseDoc
SkyscannerHotelsAutosuggestParams = TypedDict('SkyscannerHotelsAutosuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

SkyscannerHotelsDetailResponse = ModelSkyscannerHotelDetailsResponseDoc
SkyscannerHotelsDetailParams = TypedDict('SkyscannerHotelsDetailParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'hotel_id': Required[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerHotelsNearbyPoisResponse = ModelSkyscannerHotelNearbyPoisResponseDoc
SkyscannerHotelsNearbyPoisParams = TypedDict('SkyscannerHotelsNearbyPoisParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'hotel_id': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'city_id': NotRequired[str],
    'poi_id': NotRequired[str],
    'scopes': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

SkyscannerHotelsOptionsResponse = ModelSkyscannerHotelOptionsResponseDoc
SkyscannerHotelsOptionsParams = TypedDict('SkyscannerHotelsOptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SkyscannerHotelsPriceInsightsResponse = ModelSkyscannerHotelPriceInsightsResponseDoc
SkyscannerHotelsPriceInsightsParams = TypedDict('SkyscannerHotelsPriceInsightsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'entity_id': Required[str],
    'entity_type': NotRequired[Literal['City', 'District', 'Airport', 'Hotel']],
    'checkin': Required[str],
    'checkout': Required[str],
    'baseline_price': NotRequired[float],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerHotelsPricesResponse = ModelSkyscannerHotelPricesResponseDoc
SkyscannerHotelsPricesParams = TypedDict('SkyscannerHotelsPricesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'hotel_id': Required[str],
    'entity_id': NotRequired[str],
    'checkin': Required[str],
    'checkout': Required[str],
    'adults': NotRequired[int],
    'rooms': NotRequired[int],
    'child_ages': NotRequired[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
    'price_type': NotRequired[Literal['per_night', 'total']],
    'providers': NotRequired[str],
    'room_types': NotRequired[str],
    'bed_types': NotRequired[str],
    'meal_plans': NotRequired[str],
    'free_cancellation': NotRequired[bool],
    'family_friendly': NotRequired[bool],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
}, total=False)

SkyscannerHotelsReviewsResponse = ModelSkyscannerHotelReviewsResponseDoc
SkyscannerHotelsReviewsParams = TypedDict('SkyscannerHotelsReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'hotel_id': Required[str],
    'locale': NotRequired[str],
    'sort': NotRequired[Literal['recommended', 'rating_desc', 'rating_asc', 'most_recent']],
    'rating': NotRequired[Literal['rating_excellent', 'rating_good', 'rating_average', 'rating_below_average']],
    'language': NotRequired[str],
    'guest_type': NotRequired[Literal['family', 'couple', 'business', 'solo', 'group', 'other']],
    'source': NotRequired[str],
    'tag': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

SkyscannerHotelsSearchResponse = ModelSkyscannerHotelSearchResponseDoc
SkyscannerHotelsSearchParams = TypedDict('SkyscannerHotelsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'entity_id': Required[str],
    'checkin': Required[str],
    'checkout': Required[str],
    'adults': NotRequired[int],
    'rooms': NotRequired[int],
    'child_ages': NotRequired[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
    'sort': NotRequired[Literal['best', 'price_asc', 'price_desc', 'distance', 'guest_rating', 'stars_desc', 'stars_asc']],
    'price_type': NotRequired[Literal['per_night', 'total']],
    'stars': NotRequired[str],
    'guest_rating': NotRequired[Literal['3', '3.5', '4', '4.5', '5']],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
    'free_cancellation': NotRequired[bool],
    'breakfast_included': NotRequired[bool],
    'accommodation_types': NotRequired[str],
    'amenities': NotRequired[str],
    'meal_plans': NotRequired[str],
    'guest_types': NotRequired[str],
    'room_types': NotRequired[str],
    'chains': NotRequired[str],
    'districts': NotRequired[str],
    'partners': NotRequired[str],
    'labels': NotRequired[str],
    'discounts_only': NotRequired[bool],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

SkyscannerLocalesResponse = ModelSkyscannerLocalesResponseDoc
SkyscannerLocalesParams = TypedDict('SkyscannerLocalesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SkyscannerMarketsResponse = ModelSkyscannerMarketsResponseDoc
SkyscannerMarketsParams = TypedDict('SkyscannerMarketsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'locale': NotRequired[str],
}, total=False)

SkyscannerPlaceEntitiesResponse = ModelSkyscannerPlaceEntitiesResponseDoc
SkyscannerPlaceEntitiesParams = TypedDict('SkyscannerPlaceEntitiesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'entity_ids': Required[str],
    'locale': NotRequired[str],
}, total=False)

SkyscannerPlacesAutosuggestResponse = ModelSkyscannerAutosuggestResponseDoc
SkyscannerPlacesAutosuggestParams = TypedDict('SkyscannerPlacesAutosuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'destination': NotRequired[bool],
    'cities_airports_only': NotRequired[bool],
    'market': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

SkyscannerSavingsGeneratorDestinationsResponse = ModelSkyscannerSavingsGeneratorDestinationsResponseDoc
SkyscannerSavingsGeneratorDestinationsParams = TypedDict('SkyscannerSavingsGeneratorDestinationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'origin': Required[str],
    'month': Required[Literal['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11']],
    'locale': NotRequired[Literal['en-US', 'fr-FR', 'nl-NL', 'de-DE', 'es-ES', 'it-IT', 'ar-AE', 'en-GB', 'en-CA', 'en-AU', 'ko-KR', 'en-SG', 'en-IN']],
}, total=False)

SkyscannerSavingsGeneratorInsightsResponse = ModelSkyscannerSavingsGeneratorInsightsResponseDoc
SkyscannerSavingsGeneratorInsightsParams = TypedDict('SkyscannerSavingsGeneratorInsightsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'origin': Required[str],
    'destination': Required[str],
    'month': Required[Literal['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11']],
    'locale': NotRequired[Literal['en-US', 'fr-FR', 'nl-NL', 'de-DE', 'es-ES', 'it-IT', 'ar-AE', 'en-GB', 'en-CA', 'en-AU', 'ko-KR', 'en-SG', 'en-IN']],
    'currency': NotRequired[Literal['GBP', 'USD', 'EUR', 'SAR', 'CAD', 'AED', 'KRW', 'SGD', 'INR', 'AUD']],
}, total=False)

SkyscannerSavingsGeneratorMonthsResponse = ModelSkyscannerSavingsGeneratorOptionsResponseDoc
SkyscannerSavingsGeneratorMonthsParams = TypedDict('SkyscannerSavingsGeneratorMonthsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'locale': NotRequired[Literal['en-US', 'fr-FR', 'nl-NL', 'de-DE', 'es-ES', 'it-IT', 'ar-AE', 'en-GB', 'en-CA', 'en-AU', 'ko-KR', 'en-SG', 'en-IN']],
}, total=False)

SkyscannerSavingsGeneratorOriginsResponse = ModelSkyscannerSavingsGeneratorOptionsResponseDoc
SkyscannerSavingsGeneratorOriginsParams = TypedDict('SkyscannerSavingsGeneratorOriginsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'locale': NotRequired[Literal['en-US', 'fr-FR', 'nl-NL', 'de-DE', 'es-ES', 'it-IT', 'ar-AE', 'en-GB', 'en-CA', 'en-AU', 'ko-KR', 'en-SG', 'en-IN']],
}, total=False)

SkyscannerSavingsGeneratorSettingsResponse = ModelSkyscannerSavingsGeneratorSettingsResponseDoc
SkyscannerSavingsGeneratorSettingsParams = TypedDict('SkyscannerSavingsGeneratorSettingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

class SkyscannerGroup:
    @overload
    def carhire_airport_deals(self, **params: Unpack[SkyscannerCarhireAirportDealsStreamParams]) -> BinaryIO: ...
    @overload
    def carhire_airport_deals(self, **params: Unpack[SkyscannerCarhireAirportDealsTextResponseParams]) -> str: ...
    @overload
    def carhire_airport_deals(self, **params: Unpack[SkyscannerCarhireAirportDealsDefaultParams]) -> SkyscannerCarhireAirportDealsResponse: ...
    @overload
    def carhire_autosuggest(self, **params: Unpack[SkyscannerCarhireAutosuggestStreamParams]) -> BinaryIO: ...
    @overload
    def carhire_autosuggest(self, **params: Unpack[SkyscannerCarhireAutosuggestTextResponseParams]) -> str: ...
    @overload
    def carhire_autosuggest(self, **params: Unpack[SkyscannerCarhireAutosuggestDefaultParams]) -> SkyscannerCarhireAutosuggestResponse: ...
    @overload
    def carhire_city_deals(self, **params: Unpack[SkyscannerCarhireCityDealsStreamParams]) -> BinaryIO: ...
    @overload
    def carhire_city_deals(self, **params: Unpack[SkyscannerCarhireCityDealsTextResponseParams]) -> str: ...
    @overload
    def carhire_city_deals(self, **params: Unpack[SkyscannerCarhireCityDealsDefaultParams]) -> SkyscannerCarhireCityDealsResponse: ...
    @overload
    def currencies(self, **params: Unpack[SkyscannerCurrenciesStreamParams]) -> BinaryIO: ...
    @overload
    def currencies(self, **params: Unpack[SkyscannerCurrenciesTextResponseParams]) -> str: ...
    @overload
    def currencies(self, **params: Unpack[SkyscannerCurrenciesDefaultParams]) -> SkyscannerCurrenciesResponse: ...
    @overload
    def drops(self, **params: Unpack[SkyscannerDropsStreamParams]) -> BinaryIO: ...
    @overload
    def drops(self, **params: Unpack[SkyscannerDropsTextResponseParams]) -> str: ...
    @overload
    def drops(self, **params: Unpack[SkyscannerDropsDefaultParams]) -> SkyscannerDropsResponse: ...
    @overload
    def flight_board(self, **params: Unpack[SkyscannerFlightBoardStreamParams]) -> BinaryIO: ...
    @overload
    def flight_board(self, **params: Unpack[SkyscannerFlightBoardTextResponseParams]) -> str: ...
    @overload
    def flight_board(self, **params: Unpack[SkyscannerFlightBoardDefaultParams]) -> SkyscannerFlightBoardResponse: ...
    @overload
    def flights_explore(self, **params: Unpack[SkyscannerFlightsExploreStreamParams]) -> BinaryIO: ...
    @overload
    def flights_explore(self, **params: Unpack[SkyscannerFlightsExploreTextResponseParams]) -> str: ...
    @overload
    def flights_explore(self, **params: Unpack[SkyscannerFlightsExploreDefaultParams]) -> SkyscannerFlightsExploreResponse: ...
    @overload
    def flights_options(self, **params: Unpack[SkyscannerFlightsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def flights_options(self, **params: Unpack[SkyscannerFlightsOptionsTextResponseParams]) -> str: ...
    @overload
    def flights_options(self, **params: Unpack[SkyscannerFlightsOptionsDefaultParams]) -> SkyscannerFlightsOptionsResponse: ...
    @overload
    def flights_price_calendar(self, **params: Unpack[SkyscannerFlightsPriceCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def flights_price_calendar(self, **params: Unpack[SkyscannerFlightsPriceCalendarTextResponseParams]) -> str: ...
    @overload
    def flights_price_calendar(self, **params: Unpack[SkyscannerFlightsPriceCalendarDefaultParams]) -> SkyscannerFlightsPriceCalendarResponse: ...
    @overload
    def flights_price_calendar_explore(self, **params: Unpack[SkyscannerFlightsPriceCalendarExploreStreamParams]) -> BinaryIO: ...
    @overload
    def flights_price_calendar_explore(self, **params: Unpack[SkyscannerFlightsPriceCalendarExploreTextResponseParams]) -> str: ...
    @overload
    def flights_price_calendar_explore(self, **params: Unpack[SkyscannerFlightsPriceCalendarExploreDefaultParams]) -> SkyscannerFlightsPriceCalendarExploreResponse: ...
    @overload
    def flights_price_calendar_months(self, **params: Unpack[SkyscannerFlightsPriceCalendarMonthsStreamParams]) -> BinaryIO: ...
    @overload
    def flights_price_calendar_months(self, **params: Unpack[SkyscannerFlightsPriceCalendarMonthsTextResponseParams]) -> str: ...
    @overload
    def flights_price_calendar_months(self, **params: Unpack[SkyscannerFlightsPriceCalendarMonthsDefaultParams]) -> SkyscannerFlightsPriceCalendarMonthsResponse: ...
    @overload
    def flights_search(self, **params: Unpack[SkyscannerFlightsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def flights_search(self, **params: Unpack[SkyscannerFlightsSearchTextResponseParams]) -> str: ...
    @overload
    def flights_search(self, **params: Unpack[SkyscannerFlightsSearchDefaultParams]) -> SkyscannerFlightsSearchResponse: ...
    @overload
    def flight_status(self, **params: Unpack[SkyscannerFlightStatusStreamParams]) -> BinaryIO: ...
    @overload
    def flight_status(self, **params: Unpack[SkyscannerFlightStatusTextResponseParams]) -> str: ...
    @overload
    def flight_status(self, **params: Unpack[SkyscannerFlightStatusDefaultParams]) -> SkyscannerFlightStatusResponse: ...
    @overload
    def home_feed(self, **params: Unpack[SkyscannerHomeFeedStreamParams]) -> BinaryIO: ...
    @overload
    def home_feed(self, **params: Unpack[SkyscannerHomeFeedTextResponseParams]) -> str: ...
    @overload
    def home_feed(self, **params: Unpack[SkyscannerHomeFeedDefaultParams]) -> SkyscannerHomeFeedResponse: ...
    @overload
    def hotels_autosuggest(self, **params: Unpack[SkyscannerHotelsAutosuggestStreamParams]) -> BinaryIO: ...
    @overload
    def hotels_autosuggest(self, **params: Unpack[SkyscannerHotelsAutosuggestTextResponseParams]) -> str: ...
    @overload
    def hotels_autosuggest(self, **params: Unpack[SkyscannerHotelsAutosuggestDefaultParams]) -> SkyscannerHotelsAutosuggestResponse: ...
    @overload
    def hotels_detail(self, **params: Unpack[SkyscannerHotelsDetailStreamParams]) -> BinaryIO: ...
    @overload
    def hotels_detail(self, **params: Unpack[SkyscannerHotelsDetailTextResponseParams]) -> str: ...
    @overload
    def hotels_detail(self, **params: Unpack[SkyscannerHotelsDetailDefaultParams]) -> SkyscannerHotelsDetailResponse: ...
    @overload
    def hotels_nearby_pois(self, **params: Unpack[SkyscannerHotelsNearbyPoisStreamParams]) -> BinaryIO: ...
    @overload
    def hotels_nearby_pois(self, **params: Unpack[SkyscannerHotelsNearbyPoisTextResponseParams]) -> str: ...
    @overload
    def hotels_nearby_pois(self, **params: Unpack[SkyscannerHotelsNearbyPoisDefaultParams]) -> SkyscannerHotelsNearbyPoisResponse: ...
    @overload
    def hotels_options(self, **params: Unpack[SkyscannerHotelsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def hotels_options(self, **params: Unpack[SkyscannerHotelsOptionsTextResponseParams]) -> str: ...
    @overload
    def hotels_options(self, **params: Unpack[SkyscannerHotelsOptionsDefaultParams]) -> SkyscannerHotelsOptionsResponse: ...
    @overload
    def hotels_price_insights(self, **params: Unpack[SkyscannerHotelsPriceInsightsStreamParams]) -> BinaryIO: ...
    @overload
    def hotels_price_insights(self, **params: Unpack[SkyscannerHotelsPriceInsightsTextResponseParams]) -> str: ...
    @overload
    def hotels_price_insights(self, **params: Unpack[SkyscannerHotelsPriceInsightsDefaultParams]) -> SkyscannerHotelsPriceInsightsResponse: ...
    @overload
    def hotels_prices(self, **params: Unpack[SkyscannerHotelsPricesStreamParams]) -> BinaryIO: ...
    @overload
    def hotels_prices(self, **params: Unpack[SkyscannerHotelsPricesTextResponseParams]) -> str: ...
    @overload
    def hotels_prices(self, **params: Unpack[SkyscannerHotelsPricesDefaultParams]) -> SkyscannerHotelsPricesResponse: ...
    @overload
    def hotels_reviews(self, **params: Unpack[SkyscannerHotelsReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def hotels_reviews(self, **params: Unpack[SkyscannerHotelsReviewsTextResponseParams]) -> str: ...
    @overload
    def hotels_reviews(self, **params: Unpack[SkyscannerHotelsReviewsDefaultParams]) -> SkyscannerHotelsReviewsResponse: ...
    @overload
    def hotels_search(self, **params: Unpack[SkyscannerHotelsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def hotels_search(self, **params: Unpack[SkyscannerHotelsSearchTextResponseParams]) -> str: ...
    @overload
    def hotels_search(self, **params: Unpack[SkyscannerHotelsSearchDefaultParams]) -> SkyscannerHotelsSearchResponse: ...
    @overload
    def locales(self, **params: Unpack[SkyscannerLocalesStreamParams]) -> BinaryIO: ...
    @overload
    def locales(self, **params: Unpack[SkyscannerLocalesTextResponseParams]) -> str: ...
    @overload
    def locales(self, **params: Unpack[SkyscannerLocalesDefaultParams]) -> SkyscannerLocalesResponse: ...
    @overload
    def markets(self, **params: Unpack[SkyscannerMarketsStreamParams]) -> BinaryIO: ...
    @overload
    def markets(self, **params: Unpack[SkyscannerMarketsTextResponseParams]) -> str: ...
    @overload
    def markets(self, **params: Unpack[SkyscannerMarketsDefaultParams]) -> SkyscannerMarketsResponse: ...
    @overload
    def place_entities(self, **params: Unpack[SkyscannerPlaceEntitiesStreamParams]) -> BinaryIO: ...
    @overload
    def place_entities(self, **params: Unpack[SkyscannerPlaceEntitiesTextResponseParams]) -> str: ...
    @overload
    def place_entities(self, **params: Unpack[SkyscannerPlaceEntitiesDefaultParams]) -> SkyscannerPlaceEntitiesResponse: ...
    @overload
    def places_autosuggest(self, **params: Unpack[SkyscannerPlacesAutosuggestStreamParams]) -> BinaryIO: ...
    @overload
    def places_autosuggest(self, **params: Unpack[SkyscannerPlacesAutosuggestTextResponseParams]) -> str: ...
    @overload
    def places_autosuggest(self, **params: Unpack[SkyscannerPlacesAutosuggestDefaultParams]) -> SkyscannerPlacesAutosuggestResponse: ...
    @overload
    def savings_generator_destinations(self, **params: Unpack[SkyscannerSavingsGeneratorDestinationsStreamParams]) -> BinaryIO: ...
    @overload
    def savings_generator_destinations(self, **params: Unpack[SkyscannerSavingsGeneratorDestinationsTextResponseParams]) -> str: ...
    @overload
    def savings_generator_destinations(self, **params: Unpack[SkyscannerSavingsGeneratorDestinationsDefaultParams]) -> SkyscannerSavingsGeneratorDestinationsResponse: ...
    @overload
    def savings_generator_insights(self, **params: Unpack[SkyscannerSavingsGeneratorInsightsStreamParams]) -> BinaryIO: ...
    @overload
    def savings_generator_insights(self, **params: Unpack[SkyscannerSavingsGeneratorInsightsTextResponseParams]) -> str: ...
    @overload
    def savings_generator_insights(self, **params: Unpack[SkyscannerSavingsGeneratorInsightsDefaultParams]) -> SkyscannerSavingsGeneratorInsightsResponse: ...
    @overload
    def savings_generator_months(self, **params: Unpack[SkyscannerSavingsGeneratorMonthsStreamParams]) -> BinaryIO: ...
    @overload
    def savings_generator_months(self, **params: Unpack[SkyscannerSavingsGeneratorMonthsTextResponseParams]) -> str: ...
    @overload
    def savings_generator_months(self, **params: Unpack[SkyscannerSavingsGeneratorMonthsDefaultParams]) -> SkyscannerSavingsGeneratorMonthsResponse: ...
    @overload
    def savings_generator_origins(self, **params: Unpack[SkyscannerSavingsGeneratorOriginsStreamParams]) -> BinaryIO: ...
    @overload
    def savings_generator_origins(self, **params: Unpack[SkyscannerSavingsGeneratorOriginsTextResponseParams]) -> str: ...
    @overload
    def savings_generator_origins(self, **params: Unpack[SkyscannerSavingsGeneratorOriginsDefaultParams]) -> SkyscannerSavingsGeneratorOriginsResponse: ...
    @overload
    def savings_generator_settings(self, **params: Unpack[SkyscannerSavingsGeneratorSettingsStreamParams]) -> BinaryIO: ...
    @overload
    def savings_generator_settings(self, **params: Unpack[SkyscannerSavingsGeneratorSettingsTextResponseParams]) -> str: ...
    @overload
    def savings_generator_settings(self, **params: Unpack[SkyscannerSavingsGeneratorSettingsDefaultParams]) -> SkyscannerSavingsGeneratorSettingsResponse: ...

OperationId = Literal[
    'skyscanner-carhire-airport-deals',
    'skyscanner-carhire-autosuggest',
    'skyscanner-carhire-city-deals',
    'skyscanner-currencies',
    'skyscanner-drops',
    'skyscanner-flight-board',
    'skyscanner-flights-explore',
    'skyscanner-flights-options',
    'skyscanner-flights-price-calendar',
    'skyscanner-flights-price-calendar-explore',
    'skyscanner-flights-price-calendar-months',
    'skyscanner-flights-search',
    'skyscanner-flight-status',
    'skyscanner-home-feed',
    'skyscanner-hotels-autosuggest',
    'skyscanner-hotels-detail',
    'skyscanner-hotels-nearby-pois',
    'skyscanner-hotels-options',
    'skyscanner-hotels-price-insights',
    'skyscanner-hotels-prices',
    'skyscanner-hotels-reviews',
    'skyscanner-hotels-search',
    'skyscanner-locales',
    'skyscanner-markets',
    'skyscanner-place-entities',
    'skyscanner-places-autosuggest',
    'skyscanner-savings-generator-destinations',
    'skyscanner-savings-generator-insights',
    'skyscanner-savings-generator-months',
    'skyscanner-savings-generator-origins',
    'skyscanner-savings-generator-settings',
]

class CrawloraClient:
    skyscanner: SkyscannerGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-carhire-airport-deals'],
        params: SkyscannerCarhireAirportDealsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerCarhireAirportDealsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-carhire-autosuggest'],
        params: SkyscannerCarhireAutosuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerCarhireAutosuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-carhire-city-deals'],
        params: SkyscannerCarhireCityDealsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerCarhireCityDealsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-currencies'],
        params: SkyscannerCurrenciesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerCurrenciesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-drops'],
        params: SkyscannerDropsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerDropsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-flight-board'],
        params: SkyscannerFlightBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerFlightBoardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-flights-explore'],
        params: SkyscannerFlightsExploreParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerFlightsExploreResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-flights-options'],
        params: SkyscannerFlightsOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerFlightsOptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-flights-price-calendar'],
        params: SkyscannerFlightsPriceCalendarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerFlightsPriceCalendarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-flights-price-calendar-explore'],
        params: SkyscannerFlightsPriceCalendarExploreParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerFlightsPriceCalendarExploreResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-flights-price-calendar-months'],
        params: SkyscannerFlightsPriceCalendarMonthsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerFlightsPriceCalendarMonthsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-flights-search'],
        params: SkyscannerFlightsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerFlightsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-flight-status'],
        params: SkyscannerFlightStatusParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerFlightStatusResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-home-feed'],
        params: SkyscannerHomeFeedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerHomeFeedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-hotels-autosuggest'],
        params: SkyscannerHotelsAutosuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerHotelsAutosuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-hotels-detail'],
        params: SkyscannerHotelsDetailParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerHotelsDetailResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-hotels-nearby-pois'],
        params: SkyscannerHotelsNearbyPoisParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerHotelsNearbyPoisResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-hotels-options'],
        params: SkyscannerHotelsOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerHotelsOptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-hotels-price-insights'],
        params: SkyscannerHotelsPriceInsightsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerHotelsPriceInsightsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-hotels-prices'],
        params: SkyscannerHotelsPricesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerHotelsPricesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-hotels-reviews'],
        params: SkyscannerHotelsReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerHotelsReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-hotels-search'],
        params: SkyscannerHotelsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerHotelsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-locales'],
        params: SkyscannerLocalesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerLocalesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-markets'],
        params: SkyscannerMarketsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerMarketsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-place-entities'],
        params: SkyscannerPlaceEntitiesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerPlaceEntitiesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-places-autosuggest'],
        params: SkyscannerPlacesAutosuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerPlacesAutosuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-savings-generator-destinations'],
        params: SkyscannerSavingsGeneratorDestinationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerSavingsGeneratorDestinationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-savings-generator-insights'],
        params: SkyscannerSavingsGeneratorInsightsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerSavingsGeneratorInsightsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-savings-generator-months'],
        params: SkyscannerSavingsGeneratorMonthsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerSavingsGeneratorMonthsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-savings-generator-origins'],
        params: SkyscannerSavingsGeneratorOriginsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerSavingsGeneratorOriginsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['skyscanner-savings-generator-settings'],
        params: SkyscannerSavingsGeneratorSettingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerSavingsGeneratorSettingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-carhire-airport-deals'],
        params: SkyscannerCarhireAirportDealsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerCarhireAirportDealsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-carhire-autosuggest'],
        params: SkyscannerCarhireAutosuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerCarhireAutosuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-carhire-city-deals'],
        params: SkyscannerCarhireCityDealsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerCarhireCityDealsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-currencies'],
        params: SkyscannerCurrenciesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerCurrenciesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-drops'],
        params: SkyscannerDropsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerDropsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-flight-board'],
        params: SkyscannerFlightBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerFlightBoardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-flights-explore'],
        params: SkyscannerFlightsExploreParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerFlightsExploreResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-flights-options'],
        params: SkyscannerFlightsOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerFlightsOptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-flights-price-calendar'],
        params: SkyscannerFlightsPriceCalendarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerFlightsPriceCalendarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-flights-price-calendar-explore'],
        params: SkyscannerFlightsPriceCalendarExploreParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerFlightsPriceCalendarExploreResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-flights-price-calendar-months'],
        params: SkyscannerFlightsPriceCalendarMonthsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerFlightsPriceCalendarMonthsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-flights-search'],
        params: SkyscannerFlightsSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerFlightsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-flight-status'],
        params: SkyscannerFlightStatusParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerFlightStatusResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-home-feed'],
        params: SkyscannerHomeFeedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerHomeFeedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-hotels-autosuggest'],
        params: SkyscannerHotelsAutosuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerHotelsAutosuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-hotels-detail'],
        params: SkyscannerHotelsDetailParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerHotelsDetailResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-hotels-nearby-pois'],
        params: SkyscannerHotelsNearbyPoisParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerHotelsNearbyPoisResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-hotels-options'],
        params: SkyscannerHotelsOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerHotelsOptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-hotels-price-insights'],
        params: SkyscannerHotelsPriceInsightsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerHotelsPriceInsightsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-hotels-prices'],
        params: SkyscannerHotelsPricesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerHotelsPricesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-hotels-reviews'],
        params: SkyscannerHotelsReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerHotelsReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-hotels-search'],
        params: SkyscannerHotelsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerHotelsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-locales'],
        params: SkyscannerLocalesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerLocalesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-markets'],
        params: SkyscannerMarketsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerMarketsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-place-entities'],
        params: SkyscannerPlaceEntitiesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerPlaceEntitiesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-places-autosuggest'],
        params: SkyscannerPlacesAutosuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerPlacesAutosuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-savings-generator-destinations'],
        params: SkyscannerSavingsGeneratorDestinationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerSavingsGeneratorDestinationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-savings-generator-insights'],
        params: SkyscannerSavingsGeneratorInsightsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerSavingsGeneratorInsightsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-savings-generator-months'],
        params: SkyscannerSavingsGeneratorMonthsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerSavingsGeneratorMonthsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-savings-generator-origins'],
        params: SkyscannerSavingsGeneratorOriginsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerSavingsGeneratorOriginsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['skyscanner-savings-generator-settings'],
        params: SkyscannerSavingsGeneratorSettingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SkyscannerSavingsGeneratorSettingsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class SkyscannerClient(CrawloraClient):
    def __enter__(self) -> SkyscannerClient: ...
    @overload
    def carhire_airport_deals(self, **params: Unpack[SkyscannerCarhireAirportDealsStreamParams]) -> BinaryIO: ...
    @overload
    def carhire_airport_deals(self, **params: Unpack[SkyscannerCarhireAirportDealsTextResponseParams]) -> str: ...
    @overload
    def carhire_airport_deals(self, **params: Unpack[SkyscannerCarhireAirportDealsDefaultParams]) -> SkyscannerCarhireAirportDealsResponse: ...
    @overload
    def carhire_autosuggest(self, **params: Unpack[SkyscannerCarhireAutosuggestStreamParams]) -> BinaryIO: ...
    @overload
    def carhire_autosuggest(self, **params: Unpack[SkyscannerCarhireAutosuggestTextResponseParams]) -> str: ...
    @overload
    def carhire_autosuggest(self, **params: Unpack[SkyscannerCarhireAutosuggestDefaultParams]) -> SkyscannerCarhireAutosuggestResponse: ...
    @overload
    def carhire_city_deals(self, **params: Unpack[SkyscannerCarhireCityDealsStreamParams]) -> BinaryIO: ...
    @overload
    def carhire_city_deals(self, **params: Unpack[SkyscannerCarhireCityDealsTextResponseParams]) -> str: ...
    @overload
    def carhire_city_deals(self, **params: Unpack[SkyscannerCarhireCityDealsDefaultParams]) -> SkyscannerCarhireCityDealsResponse: ...
    @overload
    def currencies(self, **params: Unpack[SkyscannerCurrenciesStreamParams]) -> BinaryIO: ...
    @overload
    def currencies(self, **params: Unpack[SkyscannerCurrenciesTextResponseParams]) -> str: ...
    @overload
    def currencies(self, **params: Unpack[SkyscannerCurrenciesDefaultParams]) -> SkyscannerCurrenciesResponse: ...
    @overload
    def drops(self, **params: Unpack[SkyscannerDropsStreamParams]) -> BinaryIO: ...
    @overload
    def drops(self, **params: Unpack[SkyscannerDropsTextResponseParams]) -> str: ...
    @overload
    def drops(self, **params: Unpack[SkyscannerDropsDefaultParams]) -> SkyscannerDropsResponse: ...
    @overload
    def flight_board(self, **params: Unpack[SkyscannerFlightBoardStreamParams]) -> BinaryIO: ...
    @overload
    def flight_board(self, **params: Unpack[SkyscannerFlightBoardTextResponseParams]) -> str: ...
    @overload
    def flight_board(self, **params: Unpack[SkyscannerFlightBoardDefaultParams]) -> SkyscannerFlightBoardResponse: ...
    @overload
    def flights_explore(self, **params: Unpack[SkyscannerFlightsExploreStreamParams]) -> BinaryIO: ...
    @overload
    def flights_explore(self, **params: Unpack[SkyscannerFlightsExploreTextResponseParams]) -> str: ...
    @overload
    def flights_explore(self, **params: Unpack[SkyscannerFlightsExploreDefaultParams]) -> SkyscannerFlightsExploreResponse: ...
    @overload
    def flights_options(self, **params: Unpack[SkyscannerFlightsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def flights_options(self, **params: Unpack[SkyscannerFlightsOptionsTextResponseParams]) -> str: ...
    @overload
    def flights_options(self, **params: Unpack[SkyscannerFlightsOptionsDefaultParams]) -> SkyscannerFlightsOptionsResponse: ...
    @overload
    def flights_price_calendar(self, **params: Unpack[SkyscannerFlightsPriceCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def flights_price_calendar(self, **params: Unpack[SkyscannerFlightsPriceCalendarTextResponseParams]) -> str: ...
    @overload
    def flights_price_calendar(self, **params: Unpack[SkyscannerFlightsPriceCalendarDefaultParams]) -> SkyscannerFlightsPriceCalendarResponse: ...
    @overload
    def flights_price_calendar_explore(self, **params: Unpack[SkyscannerFlightsPriceCalendarExploreStreamParams]) -> BinaryIO: ...
    @overload
    def flights_price_calendar_explore(self, **params: Unpack[SkyscannerFlightsPriceCalendarExploreTextResponseParams]) -> str: ...
    @overload
    def flights_price_calendar_explore(self, **params: Unpack[SkyscannerFlightsPriceCalendarExploreDefaultParams]) -> SkyscannerFlightsPriceCalendarExploreResponse: ...
    @overload
    def flights_price_calendar_months(self, **params: Unpack[SkyscannerFlightsPriceCalendarMonthsStreamParams]) -> BinaryIO: ...
    @overload
    def flights_price_calendar_months(self, **params: Unpack[SkyscannerFlightsPriceCalendarMonthsTextResponseParams]) -> str: ...
    @overload
    def flights_price_calendar_months(self, **params: Unpack[SkyscannerFlightsPriceCalendarMonthsDefaultParams]) -> SkyscannerFlightsPriceCalendarMonthsResponse: ...
    @overload
    def flights_search(self, **params: Unpack[SkyscannerFlightsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def flights_search(self, **params: Unpack[SkyscannerFlightsSearchTextResponseParams]) -> str: ...
    @overload
    def flights_search(self, **params: Unpack[SkyscannerFlightsSearchDefaultParams]) -> SkyscannerFlightsSearchResponse: ...
    @overload
    def flight_status(self, **params: Unpack[SkyscannerFlightStatusStreamParams]) -> BinaryIO: ...
    @overload
    def flight_status(self, **params: Unpack[SkyscannerFlightStatusTextResponseParams]) -> str: ...
    @overload
    def flight_status(self, **params: Unpack[SkyscannerFlightStatusDefaultParams]) -> SkyscannerFlightStatusResponse: ...
    @overload
    def home_feed(self, **params: Unpack[SkyscannerHomeFeedStreamParams]) -> BinaryIO: ...
    @overload
    def home_feed(self, **params: Unpack[SkyscannerHomeFeedTextResponseParams]) -> str: ...
    @overload
    def home_feed(self, **params: Unpack[SkyscannerHomeFeedDefaultParams]) -> SkyscannerHomeFeedResponse: ...
    @overload
    def hotels_autosuggest(self, **params: Unpack[SkyscannerHotelsAutosuggestStreamParams]) -> BinaryIO: ...
    @overload
    def hotels_autosuggest(self, **params: Unpack[SkyscannerHotelsAutosuggestTextResponseParams]) -> str: ...
    @overload
    def hotels_autosuggest(self, **params: Unpack[SkyscannerHotelsAutosuggestDefaultParams]) -> SkyscannerHotelsAutosuggestResponse: ...
    @overload
    def hotels_detail(self, **params: Unpack[SkyscannerHotelsDetailStreamParams]) -> BinaryIO: ...
    @overload
    def hotels_detail(self, **params: Unpack[SkyscannerHotelsDetailTextResponseParams]) -> str: ...
    @overload
    def hotels_detail(self, **params: Unpack[SkyscannerHotelsDetailDefaultParams]) -> SkyscannerHotelsDetailResponse: ...
    @overload
    def hotels_nearby_pois(self, **params: Unpack[SkyscannerHotelsNearbyPoisStreamParams]) -> BinaryIO: ...
    @overload
    def hotels_nearby_pois(self, **params: Unpack[SkyscannerHotelsNearbyPoisTextResponseParams]) -> str: ...
    @overload
    def hotels_nearby_pois(self, **params: Unpack[SkyscannerHotelsNearbyPoisDefaultParams]) -> SkyscannerHotelsNearbyPoisResponse: ...
    @overload
    def hotels_options(self, **params: Unpack[SkyscannerHotelsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def hotels_options(self, **params: Unpack[SkyscannerHotelsOptionsTextResponseParams]) -> str: ...
    @overload
    def hotels_options(self, **params: Unpack[SkyscannerHotelsOptionsDefaultParams]) -> SkyscannerHotelsOptionsResponse: ...
    @overload
    def hotels_price_insights(self, **params: Unpack[SkyscannerHotelsPriceInsightsStreamParams]) -> BinaryIO: ...
    @overload
    def hotels_price_insights(self, **params: Unpack[SkyscannerHotelsPriceInsightsTextResponseParams]) -> str: ...
    @overload
    def hotels_price_insights(self, **params: Unpack[SkyscannerHotelsPriceInsightsDefaultParams]) -> SkyscannerHotelsPriceInsightsResponse: ...
    @overload
    def hotels_prices(self, **params: Unpack[SkyscannerHotelsPricesStreamParams]) -> BinaryIO: ...
    @overload
    def hotels_prices(self, **params: Unpack[SkyscannerHotelsPricesTextResponseParams]) -> str: ...
    @overload
    def hotels_prices(self, **params: Unpack[SkyscannerHotelsPricesDefaultParams]) -> SkyscannerHotelsPricesResponse: ...
    @overload
    def hotels_reviews(self, **params: Unpack[SkyscannerHotelsReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def hotels_reviews(self, **params: Unpack[SkyscannerHotelsReviewsTextResponseParams]) -> str: ...
    @overload
    def hotels_reviews(self, **params: Unpack[SkyscannerHotelsReviewsDefaultParams]) -> SkyscannerHotelsReviewsResponse: ...
    @overload
    def hotels_search(self, **params: Unpack[SkyscannerHotelsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def hotels_search(self, **params: Unpack[SkyscannerHotelsSearchTextResponseParams]) -> str: ...
    @overload
    def hotels_search(self, **params: Unpack[SkyscannerHotelsSearchDefaultParams]) -> SkyscannerHotelsSearchResponse: ...
    @overload
    def locales(self, **params: Unpack[SkyscannerLocalesStreamParams]) -> BinaryIO: ...
    @overload
    def locales(self, **params: Unpack[SkyscannerLocalesTextResponseParams]) -> str: ...
    @overload
    def locales(self, **params: Unpack[SkyscannerLocalesDefaultParams]) -> SkyscannerLocalesResponse: ...
    @overload
    def markets(self, **params: Unpack[SkyscannerMarketsStreamParams]) -> BinaryIO: ...
    @overload
    def markets(self, **params: Unpack[SkyscannerMarketsTextResponseParams]) -> str: ...
    @overload
    def markets(self, **params: Unpack[SkyscannerMarketsDefaultParams]) -> SkyscannerMarketsResponse: ...
    @overload
    def place_entities(self, **params: Unpack[SkyscannerPlaceEntitiesStreamParams]) -> BinaryIO: ...
    @overload
    def place_entities(self, **params: Unpack[SkyscannerPlaceEntitiesTextResponseParams]) -> str: ...
    @overload
    def place_entities(self, **params: Unpack[SkyscannerPlaceEntitiesDefaultParams]) -> SkyscannerPlaceEntitiesResponse: ...
    @overload
    def places_autosuggest(self, **params: Unpack[SkyscannerPlacesAutosuggestStreamParams]) -> BinaryIO: ...
    @overload
    def places_autosuggest(self, **params: Unpack[SkyscannerPlacesAutosuggestTextResponseParams]) -> str: ...
    @overload
    def places_autosuggest(self, **params: Unpack[SkyscannerPlacesAutosuggestDefaultParams]) -> SkyscannerPlacesAutosuggestResponse: ...
    @overload
    def savings_generator_destinations(self, **params: Unpack[SkyscannerSavingsGeneratorDestinationsStreamParams]) -> BinaryIO: ...
    @overload
    def savings_generator_destinations(self, **params: Unpack[SkyscannerSavingsGeneratorDestinationsTextResponseParams]) -> str: ...
    @overload
    def savings_generator_destinations(self, **params: Unpack[SkyscannerSavingsGeneratorDestinationsDefaultParams]) -> SkyscannerSavingsGeneratorDestinationsResponse: ...
    @overload
    def savings_generator_insights(self, **params: Unpack[SkyscannerSavingsGeneratorInsightsStreamParams]) -> BinaryIO: ...
    @overload
    def savings_generator_insights(self, **params: Unpack[SkyscannerSavingsGeneratorInsightsTextResponseParams]) -> str: ...
    @overload
    def savings_generator_insights(self, **params: Unpack[SkyscannerSavingsGeneratorInsightsDefaultParams]) -> SkyscannerSavingsGeneratorInsightsResponse: ...
    @overload
    def savings_generator_months(self, **params: Unpack[SkyscannerSavingsGeneratorMonthsStreamParams]) -> BinaryIO: ...
    @overload
    def savings_generator_months(self, **params: Unpack[SkyscannerSavingsGeneratorMonthsTextResponseParams]) -> str: ...
    @overload
    def savings_generator_months(self, **params: Unpack[SkyscannerSavingsGeneratorMonthsDefaultParams]) -> SkyscannerSavingsGeneratorMonthsResponse: ...
    @overload
    def savings_generator_origins(self, **params: Unpack[SkyscannerSavingsGeneratorOriginsStreamParams]) -> BinaryIO: ...
    @overload
    def savings_generator_origins(self, **params: Unpack[SkyscannerSavingsGeneratorOriginsTextResponseParams]) -> str: ...
    @overload
    def savings_generator_origins(self, **params: Unpack[SkyscannerSavingsGeneratorOriginsDefaultParams]) -> SkyscannerSavingsGeneratorOriginsResponse: ...
    @overload
    def savings_generator_settings(self, **params: Unpack[SkyscannerSavingsGeneratorSettingsStreamParams]) -> BinaryIO: ...
    @overload
    def savings_generator_settings(self, **params: Unpack[SkyscannerSavingsGeneratorSettingsTextResponseParams]) -> str: ...
    @overload
    def savings_generator_settings(self, **params: Unpack[SkyscannerSavingsGeneratorSettingsDefaultParams]) -> SkyscannerSavingsGeneratorSettingsResponse: ...

class AsyncSkyscannerClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncSkyscannerClient: ...
    skyscanner: _AsyncSkyscannerGroup
    @overload
    async def carhire_airport_deals(self, **params: Unpack[SkyscannerCarhireAirportDealsStreamParams]) -> BinaryIO: ...
    @overload
    async def carhire_airport_deals(self, **params: Unpack[SkyscannerCarhireAirportDealsTextResponseParams]) -> str: ...
    @overload
    async def carhire_airport_deals(self, **params: Unpack[SkyscannerCarhireAirportDealsDefaultParams]) -> SkyscannerCarhireAirportDealsResponse: ...
    @overload
    async def carhire_autosuggest(self, **params: Unpack[SkyscannerCarhireAutosuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def carhire_autosuggest(self, **params: Unpack[SkyscannerCarhireAutosuggestTextResponseParams]) -> str: ...
    @overload
    async def carhire_autosuggest(self, **params: Unpack[SkyscannerCarhireAutosuggestDefaultParams]) -> SkyscannerCarhireAutosuggestResponse: ...
    @overload
    async def carhire_city_deals(self, **params: Unpack[SkyscannerCarhireCityDealsStreamParams]) -> BinaryIO: ...
    @overload
    async def carhire_city_deals(self, **params: Unpack[SkyscannerCarhireCityDealsTextResponseParams]) -> str: ...
    @overload
    async def carhire_city_deals(self, **params: Unpack[SkyscannerCarhireCityDealsDefaultParams]) -> SkyscannerCarhireCityDealsResponse: ...
    @overload
    async def currencies(self, **params: Unpack[SkyscannerCurrenciesStreamParams]) -> BinaryIO: ...
    @overload
    async def currencies(self, **params: Unpack[SkyscannerCurrenciesTextResponseParams]) -> str: ...
    @overload
    async def currencies(self, **params: Unpack[SkyscannerCurrenciesDefaultParams]) -> SkyscannerCurrenciesResponse: ...
    @overload
    async def drops(self, **params: Unpack[SkyscannerDropsStreamParams]) -> BinaryIO: ...
    @overload
    async def drops(self, **params: Unpack[SkyscannerDropsTextResponseParams]) -> str: ...
    @overload
    async def drops(self, **params: Unpack[SkyscannerDropsDefaultParams]) -> SkyscannerDropsResponse: ...
    @overload
    async def flight_board(self, **params: Unpack[SkyscannerFlightBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def flight_board(self, **params: Unpack[SkyscannerFlightBoardTextResponseParams]) -> str: ...
    @overload
    async def flight_board(self, **params: Unpack[SkyscannerFlightBoardDefaultParams]) -> SkyscannerFlightBoardResponse: ...
    @overload
    async def flights_explore(self, **params: Unpack[SkyscannerFlightsExploreStreamParams]) -> BinaryIO: ...
    @overload
    async def flights_explore(self, **params: Unpack[SkyscannerFlightsExploreTextResponseParams]) -> str: ...
    @overload
    async def flights_explore(self, **params: Unpack[SkyscannerFlightsExploreDefaultParams]) -> SkyscannerFlightsExploreResponse: ...
    @overload
    async def flights_options(self, **params: Unpack[SkyscannerFlightsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def flights_options(self, **params: Unpack[SkyscannerFlightsOptionsTextResponseParams]) -> str: ...
    @overload
    async def flights_options(self, **params: Unpack[SkyscannerFlightsOptionsDefaultParams]) -> SkyscannerFlightsOptionsResponse: ...
    @overload
    async def flights_price_calendar(self, **params: Unpack[SkyscannerFlightsPriceCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def flights_price_calendar(self, **params: Unpack[SkyscannerFlightsPriceCalendarTextResponseParams]) -> str: ...
    @overload
    async def flights_price_calendar(self, **params: Unpack[SkyscannerFlightsPriceCalendarDefaultParams]) -> SkyscannerFlightsPriceCalendarResponse: ...
    @overload
    async def flights_price_calendar_explore(self, **params: Unpack[SkyscannerFlightsPriceCalendarExploreStreamParams]) -> BinaryIO: ...
    @overload
    async def flights_price_calendar_explore(self, **params: Unpack[SkyscannerFlightsPriceCalendarExploreTextResponseParams]) -> str: ...
    @overload
    async def flights_price_calendar_explore(self, **params: Unpack[SkyscannerFlightsPriceCalendarExploreDefaultParams]) -> SkyscannerFlightsPriceCalendarExploreResponse: ...
    @overload
    async def flights_price_calendar_months(self, **params: Unpack[SkyscannerFlightsPriceCalendarMonthsStreamParams]) -> BinaryIO: ...
    @overload
    async def flights_price_calendar_months(self, **params: Unpack[SkyscannerFlightsPriceCalendarMonthsTextResponseParams]) -> str: ...
    @overload
    async def flights_price_calendar_months(self, **params: Unpack[SkyscannerFlightsPriceCalendarMonthsDefaultParams]) -> SkyscannerFlightsPriceCalendarMonthsResponse: ...
    @overload
    async def flights_search(self, **params: Unpack[SkyscannerFlightsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def flights_search(self, **params: Unpack[SkyscannerFlightsSearchTextResponseParams]) -> str: ...
    @overload
    async def flights_search(self, **params: Unpack[SkyscannerFlightsSearchDefaultParams]) -> SkyscannerFlightsSearchResponse: ...
    @overload
    async def flight_status(self, **params: Unpack[SkyscannerFlightStatusStreamParams]) -> BinaryIO: ...
    @overload
    async def flight_status(self, **params: Unpack[SkyscannerFlightStatusTextResponseParams]) -> str: ...
    @overload
    async def flight_status(self, **params: Unpack[SkyscannerFlightStatusDefaultParams]) -> SkyscannerFlightStatusResponse: ...
    @overload
    async def home_feed(self, **params: Unpack[SkyscannerHomeFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def home_feed(self, **params: Unpack[SkyscannerHomeFeedTextResponseParams]) -> str: ...
    @overload
    async def home_feed(self, **params: Unpack[SkyscannerHomeFeedDefaultParams]) -> SkyscannerHomeFeedResponse: ...
    @overload
    async def hotels_autosuggest(self, **params: Unpack[SkyscannerHotelsAutosuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def hotels_autosuggest(self, **params: Unpack[SkyscannerHotelsAutosuggestTextResponseParams]) -> str: ...
    @overload
    async def hotels_autosuggest(self, **params: Unpack[SkyscannerHotelsAutosuggestDefaultParams]) -> SkyscannerHotelsAutosuggestResponse: ...
    @overload
    async def hotels_detail(self, **params: Unpack[SkyscannerHotelsDetailStreamParams]) -> BinaryIO: ...
    @overload
    async def hotels_detail(self, **params: Unpack[SkyscannerHotelsDetailTextResponseParams]) -> str: ...
    @overload
    async def hotels_detail(self, **params: Unpack[SkyscannerHotelsDetailDefaultParams]) -> SkyscannerHotelsDetailResponse: ...
    @overload
    async def hotels_nearby_pois(self, **params: Unpack[SkyscannerHotelsNearbyPoisStreamParams]) -> BinaryIO: ...
    @overload
    async def hotels_nearby_pois(self, **params: Unpack[SkyscannerHotelsNearbyPoisTextResponseParams]) -> str: ...
    @overload
    async def hotels_nearby_pois(self, **params: Unpack[SkyscannerHotelsNearbyPoisDefaultParams]) -> SkyscannerHotelsNearbyPoisResponse: ...
    @overload
    async def hotels_options(self, **params: Unpack[SkyscannerHotelsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def hotels_options(self, **params: Unpack[SkyscannerHotelsOptionsTextResponseParams]) -> str: ...
    @overload
    async def hotels_options(self, **params: Unpack[SkyscannerHotelsOptionsDefaultParams]) -> SkyscannerHotelsOptionsResponse: ...
    @overload
    async def hotels_price_insights(self, **params: Unpack[SkyscannerHotelsPriceInsightsStreamParams]) -> BinaryIO: ...
    @overload
    async def hotels_price_insights(self, **params: Unpack[SkyscannerHotelsPriceInsightsTextResponseParams]) -> str: ...
    @overload
    async def hotels_price_insights(self, **params: Unpack[SkyscannerHotelsPriceInsightsDefaultParams]) -> SkyscannerHotelsPriceInsightsResponse: ...
    @overload
    async def hotels_prices(self, **params: Unpack[SkyscannerHotelsPricesStreamParams]) -> BinaryIO: ...
    @overload
    async def hotels_prices(self, **params: Unpack[SkyscannerHotelsPricesTextResponseParams]) -> str: ...
    @overload
    async def hotels_prices(self, **params: Unpack[SkyscannerHotelsPricesDefaultParams]) -> SkyscannerHotelsPricesResponse: ...
    @overload
    async def hotels_reviews(self, **params: Unpack[SkyscannerHotelsReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def hotels_reviews(self, **params: Unpack[SkyscannerHotelsReviewsTextResponseParams]) -> str: ...
    @overload
    async def hotels_reviews(self, **params: Unpack[SkyscannerHotelsReviewsDefaultParams]) -> SkyscannerHotelsReviewsResponse: ...
    @overload
    async def hotels_search(self, **params: Unpack[SkyscannerHotelsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def hotels_search(self, **params: Unpack[SkyscannerHotelsSearchTextResponseParams]) -> str: ...
    @overload
    async def hotels_search(self, **params: Unpack[SkyscannerHotelsSearchDefaultParams]) -> SkyscannerHotelsSearchResponse: ...
    @overload
    async def locales(self, **params: Unpack[SkyscannerLocalesStreamParams]) -> BinaryIO: ...
    @overload
    async def locales(self, **params: Unpack[SkyscannerLocalesTextResponseParams]) -> str: ...
    @overload
    async def locales(self, **params: Unpack[SkyscannerLocalesDefaultParams]) -> SkyscannerLocalesResponse: ...
    @overload
    async def markets(self, **params: Unpack[SkyscannerMarketsStreamParams]) -> BinaryIO: ...
    @overload
    async def markets(self, **params: Unpack[SkyscannerMarketsTextResponseParams]) -> str: ...
    @overload
    async def markets(self, **params: Unpack[SkyscannerMarketsDefaultParams]) -> SkyscannerMarketsResponse: ...
    @overload
    async def place_entities(self, **params: Unpack[SkyscannerPlaceEntitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def place_entities(self, **params: Unpack[SkyscannerPlaceEntitiesTextResponseParams]) -> str: ...
    @overload
    async def place_entities(self, **params: Unpack[SkyscannerPlaceEntitiesDefaultParams]) -> SkyscannerPlaceEntitiesResponse: ...
    @overload
    async def places_autosuggest(self, **params: Unpack[SkyscannerPlacesAutosuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def places_autosuggest(self, **params: Unpack[SkyscannerPlacesAutosuggestTextResponseParams]) -> str: ...
    @overload
    async def places_autosuggest(self, **params: Unpack[SkyscannerPlacesAutosuggestDefaultParams]) -> SkyscannerPlacesAutosuggestResponse: ...
    @overload
    async def savings_generator_destinations(self, **params: Unpack[SkyscannerSavingsGeneratorDestinationsStreamParams]) -> BinaryIO: ...
    @overload
    async def savings_generator_destinations(self, **params: Unpack[SkyscannerSavingsGeneratorDestinationsTextResponseParams]) -> str: ...
    @overload
    async def savings_generator_destinations(self, **params: Unpack[SkyscannerSavingsGeneratorDestinationsDefaultParams]) -> SkyscannerSavingsGeneratorDestinationsResponse: ...
    @overload
    async def savings_generator_insights(self, **params: Unpack[SkyscannerSavingsGeneratorInsightsStreamParams]) -> BinaryIO: ...
    @overload
    async def savings_generator_insights(self, **params: Unpack[SkyscannerSavingsGeneratorInsightsTextResponseParams]) -> str: ...
    @overload
    async def savings_generator_insights(self, **params: Unpack[SkyscannerSavingsGeneratorInsightsDefaultParams]) -> SkyscannerSavingsGeneratorInsightsResponse: ...
    @overload
    async def savings_generator_months(self, **params: Unpack[SkyscannerSavingsGeneratorMonthsStreamParams]) -> BinaryIO: ...
    @overload
    async def savings_generator_months(self, **params: Unpack[SkyscannerSavingsGeneratorMonthsTextResponseParams]) -> str: ...
    @overload
    async def savings_generator_months(self, **params: Unpack[SkyscannerSavingsGeneratorMonthsDefaultParams]) -> SkyscannerSavingsGeneratorMonthsResponse: ...
    @overload
    async def savings_generator_origins(self, **params: Unpack[SkyscannerSavingsGeneratorOriginsStreamParams]) -> BinaryIO: ...
    @overload
    async def savings_generator_origins(self, **params: Unpack[SkyscannerSavingsGeneratorOriginsTextResponseParams]) -> str: ...
    @overload
    async def savings_generator_origins(self, **params: Unpack[SkyscannerSavingsGeneratorOriginsDefaultParams]) -> SkyscannerSavingsGeneratorOriginsResponse: ...
    @overload
    async def savings_generator_settings(self, **params: Unpack[SkyscannerSavingsGeneratorSettingsStreamParams]) -> BinaryIO: ...
    @overload
    async def savings_generator_settings(self, **params: Unpack[SkyscannerSavingsGeneratorSettingsTextResponseParams]) -> str: ...
    @overload
    async def savings_generator_settings(self, **params: Unpack[SkyscannerSavingsGeneratorSettingsDefaultParams]) -> SkyscannerSavingsGeneratorSettingsResponse: ...

class _AsyncSkyscannerGroup:
    @overload
    async def carhire_airport_deals(self, **params: Unpack[SkyscannerCarhireAirportDealsStreamParams]) -> BinaryIO: ...
    @overload
    async def carhire_airport_deals(self, **params: Unpack[SkyscannerCarhireAirportDealsTextResponseParams]) -> str: ...
    @overload
    async def carhire_airport_deals(self, **params: Unpack[SkyscannerCarhireAirportDealsDefaultParams]) -> SkyscannerCarhireAirportDealsResponse: ...
    @overload
    async def carhire_autosuggest(self, **params: Unpack[SkyscannerCarhireAutosuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def carhire_autosuggest(self, **params: Unpack[SkyscannerCarhireAutosuggestTextResponseParams]) -> str: ...
    @overload
    async def carhire_autosuggest(self, **params: Unpack[SkyscannerCarhireAutosuggestDefaultParams]) -> SkyscannerCarhireAutosuggestResponse: ...
    @overload
    async def carhire_city_deals(self, **params: Unpack[SkyscannerCarhireCityDealsStreamParams]) -> BinaryIO: ...
    @overload
    async def carhire_city_deals(self, **params: Unpack[SkyscannerCarhireCityDealsTextResponseParams]) -> str: ...
    @overload
    async def carhire_city_deals(self, **params: Unpack[SkyscannerCarhireCityDealsDefaultParams]) -> SkyscannerCarhireCityDealsResponse: ...
    @overload
    async def currencies(self, **params: Unpack[SkyscannerCurrenciesStreamParams]) -> BinaryIO: ...
    @overload
    async def currencies(self, **params: Unpack[SkyscannerCurrenciesTextResponseParams]) -> str: ...
    @overload
    async def currencies(self, **params: Unpack[SkyscannerCurrenciesDefaultParams]) -> SkyscannerCurrenciesResponse: ...
    @overload
    async def drops(self, **params: Unpack[SkyscannerDropsStreamParams]) -> BinaryIO: ...
    @overload
    async def drops(self, **params: Unpack[SkyscannerDropsTextResponseParams]) -> str: ...
    @overload
    async def drops(self, **params: Unpack[SkyscannerDropsDefaultParams]) -> SkyscannerDropsResponse: ...
    @overload
    async def flight_board(self, **params: Unpack[SkyscannerFlightBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def flight_board(self, **params: Unpack[SkyscannerFlightBoardTextResponseParams]) -> str: ...
    @overload
    async def flight_board(self, **params: Unpack[SkyscannerFlightBoardDefaultParams]) -> SkyscannerFlightBoardResponse: ...
    @overload
    async def flights_explore(self, **params: Unpack[SkyscannerFlightsExploreStreamParams]) -> BinaryIO: ...
    @overload
    async def flights_explore(self, **params: Unpack[SkyscannerFlightsExploreTextResponseParams]) -> str: ...
    @overload
    async def flights_explore(self, **params: Unpack[SkyscannerFlightsExploreDefaultParams]) -> SkyscannerFlightsExploreResponse: ...
    @overload
    async def flights_options(self, **params: Unpack[SkyscannerFlightsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def flights_options(self, **params: Unpack[SkyscannerFlightsOptionsTextResponseParams]) -> str: ...
    @overload
    async def flights_options(self, **params: Unpack[SkyscannerFlightsOptionsDefaultParams]) -> SkyscannerFlightsOptionsResponse: ...
    @overload
    async def flights_price_calendar(self, **params: Unpack[SkyscannerFlightsPriceCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def flights_price_calendar(self, **params: Unpack[SkyscannerFlightsPriceCalendarTextResponseParams]) -> str: ...
    @overload
    async def flights_price_calendar(self, **params: Unpack[SkyscannerFlightsPriceCalendarDefaultParams]) -> SkyscannerFlightsPriceCalendarResponse: ...
    @overload
    async def flights_price_calendar_explore(self, **params: Unpack[SkyscannerFlightsPriceCalendarExploreStreamParams]) -> BinaryIO: ...
    @overload
    async def flights_price_calendar_explore(self, **params: Unpack[SkyscannerFlightsPriceCalendarExploreTextResponseParams]) -> str: ...
    @overload
    async def flights_price_calendar_explore(self, **params: Unpack[SkyscannerFlightsPriceCalendarExploreDefaultParams]) -> SkyscannerFlightsPriceCalendarExploreResponse: ...
    @overload
    async def flights_price_calendar_months(self, **params: Unpack[SkyscannerFlightsPriceCalendarMonthsStreamParams]) -> BinaryIO: ...
    @overload
    async def flights_price_calendar_months(self, **params: Unpack[SkyscannerFlightsPriceCalendarMonthsTextResponseParams]) -> str: ...
    @overload
    async def flights_price_calendar_months(self, **params: Unpack[SkyscannerFlightsPriceCalendarMonthsDefaultParams]) -> SkyscannerFlightsPriceCalendarMonthsResponse: ...
    @overload
    async def flights_search(self, **params: Unpack[SkyscannerFlightsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def flights_search(self, **params: Unpack[SkyscannerFlightsSearchTextResponseParams]) -> str: ...
    @overload
    async def flights_search(self, **params: Unpack[SkyscannerFlightsSearchDefaultParams]) -> SkyscannerFlightsSearchResponse: ...
    @overload
    async def flight_status(self, **params: Unpack[SkyscannerFlightStatusStreamParams]) -> BinaryIO: ...
    @overload
    async def flight_status(self, **params: Unpack[SkyscannerFlightStatusTextResponseParams]) -> str: ...
    @overload
    async def flight_status(self, **params: Unpack[SkyscannerFlightStatusDefaultParams]) -> SkyscannerFlightStatusResponse: ...
    @overload
    async def home_feed(self, **params: Unpack[SkyscannerHomeFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def home_feed(self, **params: Unpack[SkyscannerHomeFeedTextResponseParams]) -> str: ...
    @overload
    async def home_feed(self, **params: Unpack[SkyscannerHomeFeedDefaultParams]) -> SkyscannerHomeFeedResponse: ...
    @overload
    async def hotels_autosuggest(self, **params: Unpack[SkyscannerHotelsAutosuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def hotels_autosuggest(self, **params: Unpack[SkyscannerHotelsAutosuggestTextResponseParams]) -> str: ...
    @overload
    async def hotels_autosuggest(self, **params: Unpack[SkyscannerHotelsAutosuggestDefaultParams]) -> SkyscannerHotelsAutosuggestResponse: ...
    @overload
    async def hotels_detail(self, **params: Unpack[SkyscannerHotelsDetailStreamParams]) -> BinaryIO: ...
    @overload
    async def hotels_detail(self, **params: Unpack[SkyscannerHotelsDetailTextResponseParams]) -> str: ...
    @overload
    async def hotels_detail(self, **params: Unpack[SkyscannerHotelsDetailDefaultParams]) -> SkyscannerHotelsDetailResponse: ...
    @overload
    async def hotels_nearby_pois(self, **params: Unpack[SkyscannerHotelsNearbyPoisStreamParams]) -> BinaryIO: ...
    @overload
    async def hotels_nearby_pois(self, **params: Unpack[SkyscannerHotelsNearbyPoisTextResponseParams]) -> str: ...
    @overload
    async def hotels_nearby_pois(self, **params: Unpack[SkyscannerHotelsNearbyPoisDefaultParams]) -> SkyscannerHotelsNearbyPoisResponse: ...
    @overload
    async def hotels_options(self, **params: Unpack[SkyscannerHotelsOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def hotels_options(self, **params: Unpack[SkyscannerHotelsOptionsTextResponseParams]) -> str: ...
    @overload
    async def hotels_options(self, **params: Unpack[SkyscannerHotelsOptionsDefaultParams]) -> SkyscannerHotelsOptionsResponse: ...
    @overload
    async def hotels_price_insights(self, **params: Unpack[SkyscannerHotelsPriceInsightsStreamParams]) -> BinaryIO: ...
    @overload
    async def hotels_price_insights(self, **params: Unpack[SkyscannerHotelsPriceInsightsTextResponseParams]) -> str: ...
    @overload
    async def hotels_price_insights(self, **params: Unpack[SkyscannerHotelsPriceInsightsDefaultParams]) -> SkyscannerHotelsPriceInsightsResponse: ...
    @overload
    async def hotels_prices(self, **params: Unpack[SkyscannerHotelsPricesStreamParams]) -> BinaryIO: ...
    @overload
    async def hotels_prices(self, **params: Unpack[SkyscannerHotelsPricesTextResponseParams]) -> str: ...
    @overload
    async def hotels_prices(self, **params: Unpack[SkyscannerHotelsPricesDefaultParams]) -> SkyscannerHotelsPricesResponse: ...
    @overload
    async def hotels_reviews(self, **params: Unpack[SkyscannerHotelsReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def hotels_reviews(self, **params: Unpack[SkyscannerHotelsReviewsTextResponseParams]) -> str: ...
    @overload
    async def hotels_reviews(self, **params: Unpack[SkyscannerHotelsReviewsDefaultParams]) -> SkyscannerHotelsReviewsResponse: ...
    @overload
    async def hotels_search(self, **params: Unpack[SkyscannerHotelsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def hotels_search(self, **params: Unpack[SkyscannerHotelsSearchTextResponseParams]) -> str: ...
    @overload
    async def hotels_search(self, **params: Unpack[SkyscannerHotelsSearchDefaultParams]) -> SkyscannerHotelsSearchResponse: ...
    @overload
    async def locales(self, **params: Unpack[SkyscannerLocalesStreamParams]) -> BinaryIO: ...
    @overload
    async def locales(self, **params: Unpack[SkyscannerLocalesTextResponseParams]) -> str: ...
    @overload
    async def locales(self, **params: Unpack[SkyscannerLocalesDefaultParams]) -> SkyscannerLocalesResponse: ...
    @overload
    async def markets(self, **params: Unpack[SkyscannerMarketsStreamParams]) -> BinaryIO: ...
    @overload
    async def markets(self, **params: Unpack[SkyscannerMarketsTextResponseParams]) -> str: ...
    @overload
    async def markets(self, **params: Unpack[SkyscannerMarketsDefaultParams]) -> SkyscannerMarketsResponse: ...
    @overload
    async def place_entities(self, **params: Unpack[SkyscannerPlaceEntitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def place_entities(self, **params: Unpack[SkyscannerPlaceEntitiesTextResponseParams]) -> str: ...
    @overload
    async def place_entities(self, **params: Unpack[SkyscannerPlaceEntitiesDefaultParams]) -> SkyscannerPlaceEntitiesResponse: ...
    @overload
    async def places_autosuggest(self, **params: Unpack[SkyscannerPlacesAutosuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def places_autosuggest(self, **params: Unpack[SkyscannerPlacesAutosuggestTextResponseParams]) -> str: ...
    @overload
    async def places_autosuggest(self, **params: Unpack[SkyscannerPlacesAutosuggestDefaultParams]) -> SkyscannerPlacesAutosuggestResponse: ...
    @overload
    async def savings_generator_destinations(self, **params: Unpack[SkyscannerSavingsGeneratorDestinationsStreamParams]) -> BinaryIO: ...
    @overload
    async def savings_generator_destinations(self, **params: Unpack[SkyscannerSavingsGeneratorDestinationsTextResponseParams]) -> str: ...
    @overload
    async def savings_generator_destinations(self, **params: Unpack[SkyscannerSavingsGeneratorDestinationsDefaultParams]) -> SkyscannerSavingsGeneratorDestinationsResponse: ...
    @overload
    async def savings_generator_insights(self, **params: Unpack[SkyscannerSavingsGeneratorInsightsStreamParams]) -> BinaryIO: ...
    @overload
    async def savings_generator_insights(self, **params: Unpack[SkyscannerSavingsGeneratorInsightsTextResponseParams]) -> str: ...
    @overload
    async def savings_generator_insights(self, **params: Unpack[SkyscannerSavingsGeneratorInsightsDefaultParams]) -> SkyscannerSavingsGeneratorInsightsResponse: ...
    @overload
    async def savings_generator_months(self, **params: Unpack[SkyscannerSavingsGeneratorMonthsStreamParams]) -> BinaryIO: ...
    @overload
    async def savings_generator_months(self, **params: Unpack[SkyscannerSavingsGeneratorMonthsTextResponseParams]) -> str: ...
    @overload
    async def savings_generator_months(self, **params: Unpack[SkyscannerSavingsGeneratorMonthsDefaultParams]) -> SkyscannerSavingsGeneratorMonthsResponse: ...
    @overload
    async def savings_generator_origins(self, **params: Unpack[SkyscannerSavingsGeneratorOriginsStreamParams]) -> BinaryIO: ...
    @overload
    async def savings_generator_origins(self, **params: Unpack[SkyscannerSavingsGeneratorOriginsTextResponseParams]) -> str: ...
    @overload
    async def savings_generator_origins(self, **params: Unpack[SkyscannerSavingsGeneratorOriginsDefaultParams]) -> SkyscannerSavingsGeneratorOriginsResponse: ...
    @overload
    async def savings_generator_settings(self, **params: Unpack[SkyscannerSavingsGeneratorSettingsStreamParams]) -> BinaryIO: ...
    @overload
    async def savings_generator_settings(self, **params: Unpack[SkyscannerSavingsGeneratorSettingsTextResponseParams]) -> str: ...
    @overload
    async def savings_generator_settings(self, **params: Unpack[SkyscannerSavingsGeneratorSettingsDefaultParams]) -> SkyscannerSavingsGeneratorSettingsResponse: ...

SkyscannerCarhireAirportDealsDefaultParams = TypedDict('SkyscannerCarhireAirportDealsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'airport_code': Required[str],
    'slug': Required[str],
}, total=False)

SkyscannerCarhireAirportDealsTextResponseParams = TypedDict('SkyscannerCarhireAirportDealsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'airport_code': Required[str],
    'slug': Required[str],
}, total=False)

SkyscannerCarhireAirportDealsStreamParams = TypedDict('SkyscannerCarhireAirportDealsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'airport_code': Required[str],
    'slug': Required[str],
}, total=False)

SkyscannerCarhireAutosuggestDefaultParams = TypedDict('SkyscannerCarhireAutosuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

SkyscannerCarhireAutosuggestTextResponseParams = TypedDict('SkyscannerCarhireAutosuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

SkyscannerCarhireAutosuggestStreamParams = TypedDict('SkyscannerCarhireAutosuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

SkyscannerCarhireCityDealsDefaultParams = TypedDict('SkyscannerCarhireCityDealsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'entity_id': Required[str],
    'slug': NotRequired[str],
}, total=False)

SkyscannerCarhireCityDealsTextResponseParams = TypedDict('SkyscannerCarhireCityDealsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'entity_id': Required[str],
    'slug': NotRequired[str],
}, total=False)

SkyscannerCarhireCityDealsStreamParams = TypedDict('SkyscannerCarhireCityDealsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'entity_id': Required[str],
    'slug': NotRequired[str],
}, total=False)

SkyscannerCurrenciesDefaultParams = TypedDict('SkyscannerCurrenciesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SkyscannerCurrenciesTextResponseParams = TypedDict('SkyscannerCurrenciesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SkyscannerCurrenciesStreamParams = TypedDict('SkyscannerCurrenciesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SkyscannerDropsDefaultParams = TypedDict('SkyscannerDropsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'origin': Required[str],
    'adults': NotRequired[Literal[1, 2, 3, 4, 5, 6, 7, 8]],
    'children_ages': NotRequired[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerDropsTextResponseParams = TypedDict('SkyscannerDropsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'origin': Required[str],
    'adults': NotRequired[Literal[1, 2, 3, 4, 5, 6, 7, 8]],
    'children_ages': NotRequired[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerDropsStreamParams = TypedDict('SkyscannerDropsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'origin': Required[str],
    'adults': NotRequired[Literal[1, 2, 3, 4, 5, 6, 7, 8]],
    'children_ages': NotRequired[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerFlightBoardDefaultParams = TypedDict('SkyscannerFlightBoardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'airport': Required[str],
    'direction': Required[Literal['arrivals', 'departures']],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'include_flight_tracker_urls': NotRequired[bool],
}, total=False)

SkyscannerFlightBoardTextResponseParams = TypedDict('SkyscannerFlightBoardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'airport': Required[str],
    'direction': Required[Literal['arrivals', 'departures']],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'include_flight_tracker_urls': NotRequired[bool],
}, total=False)

SkyscannerFlightBoardStreamParams = TypedDict('SkyscannerFlightBoardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'airport': Required[str],
    'direction': Required[Literal['arrivals', 'departures']],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'include_flight_tracker_urls': NotRequired[bool],
}, total=False)

SkyscannerFlightsExploreDefaultParams = TypedDict('SkyscannerFlightsExploreDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'origin': Required[str],
    'destination': NotRequired[str],
    'depart': NotRequired[str],
    'return': NotRequired[str],
    'adults': NotRequired[int],
    'child_ages': NotRequired[str],
    'cabin_class': NotRequired[Literal['economy', 'premium_economy', 'business', 'first']],
    'bucket': NotRequired[Literal['CHEAPEST_FLIGHTS', 'DIRECT', 'POPULAR', 'UNDERRATED_DESTINATIONS', 'BEACH', 'ART_AND_CULTURE', 'GREAT_FOOD', 'OUTDOOR_ADVENTURES', 'NIGHTLIFE_AND_ENTERTAINMENT']],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

SkyscannerFlightsExploreTextResponseParams = TypedDict('SkyscannerFlightsExploreTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'origin': Required[str],
    'destination': NotRequired[str],
    'depart': NotRequired[str],
    'return': NotRequired[str],
    'adults': NotRequired[int],
    'child_ages': NotRequired[str],
    'cabin_class': NotRequired[Literal['economy', 'premium_economy', 'business', 'first']],
    'bucket': NotRequired[Literal['CHEAPEST_FLIGHTS', 'DIRECT', 'POPULAR', 'UNDERRATED_DESTINATIONS', 'BEACH', 'ART_AND_CULTURE', 'GREAT_FOOD', 'OUTDOOR_ADVENTURES', 'NIGHTLIFE_AND_ENTERTAINMENT']],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

SkyscannerFlightsExploreStreamParams = TypedDict('SkyscannerFlightsExploreStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'origin': Required[str],
    'destination': NotRequired[str],
    'depart': NotRequired[str],
    'return': NotRequired[str],
    'adults': NotRequired[int],
    'child_ages': NotRequired[str],
    'cabin_class': NotRequired[Literal['economy', 'premium_economy', 'business', 'first']],
    'bucket': NotRequired[Literal['CHEAPEST_FLIGHTS', 'DIRECT', 'POPULAR', 'UNDERRATED_DESTINATIONS', 'BEACH', 'ART_AND_CULTURE', 'GREAT_FOOD', 'OUTDOOR_ADVENTURES', 'NIGHTLIFE_AND_ENTERTAINMENT']],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

SkyscannerFlightsOptionsDefaultParams = TypedDict('SkyscannerFlightsOptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SkyscannerFlightsOptionsTextResponseParams = TypedDict('SkyscannerFlightsOptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SkyscannerFlightsOptionsStreamParams = TypedDict('SkyscannerFlightsOptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SkyscannerFlightsPriceCalendarDefaultParams = TypedDict('SkyscannerFlightsPriceCalendarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'origin': Required[str],
    'destination': Required[str],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerFlightsPriceCalendarTextResponseParams = TypedDict('SkyscannerFlightsPriceCalendarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'origin': Required[str],
    'destination': Required[str],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerFlightsPriceCalendarStreamParams = TypedDict('SkyscannerFlightsPriceCalendarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'origin': Required[str],
    'destination': Required[str],
    'from': NotRequired[str],
    'to': NotRequired[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerFlightsPriceCalendarExploreDefaultParams = TypedDict('SkyscannerFlightsPriceCalendarExploreDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'origin': Required[str],
    'destination': Required[str],
    'start_date': NotRequired[str],
    'trip_type': NotRequired[Literal['return', 'one_way']],
    'fixed_departure': NotRequired[bool],
    'direct_only': NotRequired[bool],
    'market': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerFlightsPriceCalendarExploreTextResponseParams = TypedDict('SkyscannerFlightsPriceCalendarExploreTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'origin': Required[str],
    'destination': Required[str],
    'start_date': NotRequired[str],
    'trip_type': NotRequired[Literal['return', 'one_way']],
    'fixed_departure': NotRequired[bool],
    'direct_only': NotRequired[bool],
    'market': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerFlightsPriceCalendarExploreStreamParams = TypedDict('SkyscannerFlightsPriceCalendarExploreStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'origin': Required[str],
    'destination': Required[str],
    'start_date': NotRequired[str],
    'trip_type': NotRequired[Literal['return', 'one_way']],
    'fixed_departure': NotRequired[bool],
    'direct_only': NotRequired[bool],
    'market': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerFlightsPriceCalendarMonthsDefaultParams = TypedDict('SkyscannerFlightsPriceCalendarMonthsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'origin': Required[str],
    'destination': Required[str],
    'direct_only': NotRequired[bool],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerFlightsPriceCalendarMonthsTextResponseParams = TypedDict('SkyscannerFlightsPriceCalendarMonthsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'origin': Required[str],
    'destination': Required[str],
    'direct_only': NotRequired[bool],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerFlightsPriceCalendarMonthsStreamParams = TypedDict('SkyscannerFlightsPriceCalendarMonthsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'origin': Required[str],
    'destination': Required[str],
    'direct_only': NotRequired[bool],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerFlightsSearchDefaultParams = TypedDict('SkyscannerFlightsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'origin': NotRequired[str],
    'destination': NotRequired[str],
    'depart_date': NotRequired[str],
    'return_date': NotRequired[str],
    'legs': NotRequired[str],
    'adults': NotRequired[int],
    'child_ages': NotRequired[str],
    'cabin_class': NotRequired[Literal['economy', 'premium_economy', 'business', 'first']],
    'nearby_origin_airports': NotRequired[bool],
    'nearby_destination_airports': NotRequired[bool],
    'bags': NotRequired[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
    'sort': NotRequired[Literal['best', 'cheapest', 'fastest', 'departure_outbound_asc', 'departure_inbound_asc']],
    'stops': NotRequired[str],
    'airlines': NotRequired[str],
    'alliances': NotRequired[str],
    'max_duration': NotRequired[int],
    'outbound_departure': NotRequired[str],
    'inbound_departure': NotRequired[str],
    'layover_airports': NotRequired[str],
    'max_layover': NotRequired[int],
    'greener_only': NotRequired[bool],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

SkyscannerFlightsSearchTextResponseParams = TypedDict('SkyscannerFlightsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'origin': NotRequired[str],
    'destination': NotRequired[str],
    'depart_date': NotRequired[str],
    'return_date': NotRequired[str],
    'legs': NotRequired[str],
    'adults': NotRequired[int],
    'child_ages': NotRequired[str],
    'cabin_class': NotRequired[Literal['economy', 'premium_economy', 'business', 'first']],
    'nearby_origin_airports': NotRequired[bool],
    'nearby_destination_airports': NotRequired[bool],
    'bags': NotRequired[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
    'sort': NotRequired[Literal['best', 'cheapest', 'fastest', 'departure_outbound_asc', 'departure_inbound_asc']],
    'stops': NotRequired[str],
    'airlines': NotRequired[str],
    'alliances': NotRequired[str],
    'max_duration': NotRequired[int],
    'outbound_departure': NotRequired[str],
    'inbound_departure': NotRequired[str],
    'layover_airports': NotRequired[str],
    'max_layover': NotRequired[int],
    'greener_only': NotRequired[bool],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

SkyscannerFlightsSearchStreamParams = TypedDict('SkyscannerFlightsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'origin': NotRequired[str],
    'destination': NotRequired[str],
    'depart_date': NotRequired[str],
    'return_date': NotRequired[str],
    'legs': NotRequired[str],
    'adults': NotRequired[int],
    'child_ages': NotRequired[str],
    'cabin_class': NotRequired[Literal['economy', 'premium_economy', 'business', 'first']],
    'nearby_origin_airports': NotRequired[bool],
    'nearby_destination_airports': NotRequired[bool],
    'bags': NotRequired[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
    'sort': NotRequired[Literal['best', 'cheapest', 'fastest', 'departure_outbound_asc', 'departure_inbound_asc']],
    'stops': NotRequired[str],
    'airlines': NotRequired[str],
    'alliances': NotRequired[str],
    'max_duration': NotRequired[int],
    'outbound_departure': NotRequired[str],
    'inbound_departure': NotRequired[str],
    'layover_airports': NotRequired[str],
    'max_layover': NotRequired[int],
    'greener_only': NotRequired[bool],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

SkyscannerFlightStatusDefaultParams = TypedDict('SkyscannerFlightStatusDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'flight_number': Required[str],
}, total=False)

SkyscannerFlightStatusTextResponseParams = TypedDict('SkyscannerFlightStatusTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'flight_number': Required[str],
}, total=False)

SkyscannerFlightStatusStreamParams = TypedDict('SkyscannerFlightStatusStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'flight_number': Required[str],
}, total=False)

SkyscannerHomeFeedDefaultParams = TypedDict('SkyscannerHomeFeedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
    'last_origin': NotRequired[str],
    'last_destination': NotRequired[str],
    'personalised': NotRequired[bool],
    'sponsored_preview_id': NotRequired[str],
}, total=False)

SkyscannerHomeFeedTextResponseParams = TypedDict('SkyscannerHomeFeedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
    'last_origin': NotRequired[str],
    'last_destination': NotRequired[str],
    'personalised': NotRequired[bool],
    'sponsored_preview_id': NotRequired[str],
}, total=False)

SkyscannerHomeFeedStreamParams = TypedDict('SkyscannerHomeFeedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
    'last_origin': NotRequired[str],
    'last_destination': NotRequired[str],
    'personalised': NotRequired[bool],
    'sponsored_preview_id': NotRequired[str],
}, total=False)

SkyscannerHotelsAutosuggestDefaultParams = TypedDict('SkyscannerHotelsAutosuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

SkyscannerHotelsAutosuggestTextResponseParams = TypedDict('SkyscannerHotelsAutosuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

SkyscannerHotelsAutosuggestStreamParams = TypedDict('SkyscannerHotelsAutosuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

SkyscannerHotelsDetailDefaultParams = TypedDict('SkyscannerHotelsDetailDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'hotel_id': Required[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerHotelsDetailTextResponseParams = TypedDict('SkyscannerHotelsDetailTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'hotel_id': Required[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerHotelsDetailStreamParams = TypedDict('SkyscannerHotelsDetailStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'hotel_id': Required[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerHotelsNearbyPoisDefaultParams = TypedDict('SkyscannerHotelsNearbyPoisDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'hotel_id': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'city_id': NotRequired[str],
    'poi_id': NotRequired[str],
    'scopes': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

SkyscannerHotelsNearbyPoisTextResponseParams = TypedDict('SkyscannerHotelsNearbyPoisTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'hotel_id': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'city_id': NotRequired[str],
    'poi_id': NotRequired[str],
    'scopes': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

SkyscannerHotelsNearbyPoisStreamParams = TypedDict('SkyscannerHotelsNearbyPoisStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'hotel_id': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'city_id': NotRequired[str],
    'poi_id': NotRequired[str],
    'scopes': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

SkyscannerHotelsOptionsDefaultParams = TypedDict('SkyscannerHotelsOptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SkyscannerHotelsOptionsTextResponseParams = TypedDict('SkyscannerHotelsOptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SkyscannerHotelsOptionsStreamParams = TypedDict('SkyscannerHotelsOptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SkyscannerHotelsPriceInsightsDefaultParams = TypedDict('SkyscannerHotelsPriceInsightsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'entity_id': Required[str],
    'entity_type': NotRequired[Literal['City', 'District', 'Airport', 'Hotel']],
    'checkin': Required[str],
    'checkout': Required[str],
    'baseline_price': NotRequired[float],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerHotelsPriceInsightsTextResponseParams = TypedDict('SkyscannerHotelsPriceInsightsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'entity_id': Required[str],
    'entity_type': NotRequired[Literal['City', 'District', 'Airport', 'Hotel']],
    'checkin': Required[str],
    'checkout': Required[str],
    'baseline_price': NotRequired[float],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerHotelsPriceInsightsStreamParams = TypedDict('SkyscannerHotelsPriceInsightsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'entity_id': Required[str],
    'entity_type': NotRequired[Literal['City', 'District', 'Airport', 'Hotel']],
    'checkin': Required[str],
    'checkout': Required[str],
    'baseline_price': NotRequired[float],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
}, total=False)

SkyscannerHotelsPricesDefaultParams = TypedDict('SkyscannerHotelsPricesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'hotel_id': Required[str],
    'entity_id': NotRequired[str],
    'checkin': Required[str],
    'checkout': Required[str],
    'adults': NotRequired[int],
    'rooms': NotRequired[int],
    'child_ages': NotRequired[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
    'price_type': NotRequired[Literal['per_night', 'total']],
    'providers': NotRequired[str],
    'room_types': NotRequired[str],
    'bed_types': NotRequired[str],
    'meal_plans': NotRequired[str],
    'free_cancellation': NotRequired[bool],
    'family_friendly': NotRequired[bool],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
}, total=False)

SkyscannerHotelsPricesTextResponseParams = TypedDict('SkyscannerHotelsPricesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'hotel_id': Required[str],
    'entity_id': NotRequired[str],
    'checkin': Required[str],
    'checkout': Required[str],
    'adults': NotRequired[int],
    'rooms': NotRequired[int],
    'child_ages': NotRequired[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
    'price_type': NotRequired[Literal['per_night', 'total']],
    'providers': NotRequired[str],
    'room_types': NotRequired[str],
    'bed_types': NotRequired[str],
    'meal_plans': NotRequired[str],
    'free_cancellation': NotRequired[bool],
    'family_friendly': NotRequired[bool],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
}, total=False)

SkyscannerHotelsPricesStreamParams = TypedDict('SkyscannerHotelsPricesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'hotel_id': Required[str],
    'entity_id': NotRequired[str],
    'checkin': Required[str],
    'checkout': Required[str],
    'adults': NotRequired[int],
    'rooms': NotRequired[int],
    'child_ages': NotRequired[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
    'price_type': NotRequired[Literal['per_night', 'total']],
    'providers': NotRequired[str],
    'room_types': NotRequired[str],
    'bed_types': NotRequired[str],
    'meal_plans': NotRequired[str],
    'free_cancellation': NotRequired[bool],
    'family_friendly': NotRequired[bool],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
}, total=False)

SkyscannerHotelsReviewsDefaultParams = TypedDict('SkyscannerHotelsReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'hotel_id': Required[str],
    'locale': NotRequired[str],
    'sort': NotRequired[Literal['recommended', 'rating_desc', 'rating_asc', 'most_recent']],
    'rating': NotRequired[Literal['rating_excellent', 'rating_good', 'rating_average', 'rating_below_average']],
    'language': NotRequired[str],
    'guest_type': NotRequired[Literal['family', 'couple', 'business', 'solo', 'group', 'other']],
    'source': NotRequired[str],
    'tag': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

SkyscannerHotelsReviewsTextResponseParams = TypedDict('SkyscannerHotelsReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'hotel_id': Required[str],
    'locale': NotRequired[str],
    'sort': NotRequired[Literal['recommended', 'rating_desc', 'rating_asc', 'most_recent']],
    'rating': NotRequired[Literal['rating_excellent', 'rating_good', 'rating_average', 'rating_below_average']],
    'language': NotRequired[str],
    'guest_type': NotRequired[Literal['family', 'couple', 'business', 'solo', 'group', 'other']],
    'source': NotRequired[str],
    'tag': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

SkyscannerHotelsReviewsStreamParams = TypedDict('SkyscannerHotelsReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'hotel_id': Required[str],
    'locale': NotRequired[str],
    'sort': NotRequired[Literal['recommended', 'rating_desc', 'rating_asc', 'most_recent']],
    'rating': NotRequired[Literal['rating_excellent', 'rating_good', 'rating_average', 'rating_below_average']],
    'language': NotRequired[str],
    'guest_type': NotRequired[Literal['family', 'couple', 'business', 'solo', 'group', 'other']],
    'source': NotRequired[str],
    'tag': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

SkyscannerHotelsSearchDefaultParams = TypedDict('SkyscannerHotelsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'entity_id': Required[str],
    'checkin': Required[str],
    'checkout': Required[str],
    'adults': NotRequired[int],
    'rooms': NotRequired[int],
    'child_ages': NotRequired[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
    'sort': NotRequired[Literal['best', 'price_asc', 'price_desc', 'distance', 'guest_rating', 'stars_desc', 'stars_asc']],
    'price_type': NotRequired[Literal['per_night', 'total']],
    'stars': NotRequired[str],
    'guest_rating': NotRequired[Literal['3', '3.5', '4', '4.5', '5']],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
    'free_cancellation': NotRequired[bool],
    'breakfast_included': NotRequired[bool],
    'accommodation_types': NotRequired[str],
    'amenities': NotRequired[str],
    'meal_plans': NotRequired[str],
    'guest_types': NotRequired[str],
    'room_types': NotRequired[str],
    'chains': NotRequired[str],
    'districts': NotRequired[str],
    'partners': NotRequired[str],
    'labels': NotRequired[str],
    'discounts_only': NotRequired[bool],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

SkyscannerHotelsSearchTextResponseParams = TypedDict('SkyscannerHotelsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'entity_id': Required[str],
    'checkin': Required[str],
    'checkout': Required[str],
    'adults': NotRequired[int],
    'rooms': NotRequired[int],
    'child_ages': NotRequired[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
    'sort': NotRequired[Literal['best', 'price_asc', 'price_desc', 'distance', 'guest_rating', 'stars_desc', 'stars_asc']],
    'price_type': NotRequired[Literal['per_night', 'total']],
    'stars': NotRequired[str],
    'guest_rating': NotRequired[Literal['3', '3.5', '4', '4.5', '5']],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
    'free_cancellation': NotRequired[bool],
    'breakfast_included': NotRequired[bool],
    'accommodation_types': NotRequired[str],
    'amenities': NotRequired[str],
    'meal_plans': NotRequired[str],
    'guest_types': NotRequired[str],
    'room_types': NotRequired[str],
    'chains': NotRequired[str],
    'districts': NotRequired[str],
    'partners': NotRequired[str],
    'labels': NotRequired[str],
    'discounts_only': NotRequired[bool],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

SkyscannerHotelsSearchStreamParams = TypedDict('SkyscannerHotelsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'entity_id': Required[str],
    'checkin': Required[str],
    'checkout': Required[str],
    'adults': NotRequired[int],
    'rooms': NotRequired[int],
    'child_ages': NotRequired[str],
    'market': NotRequired[str],
    'locale': NotRequired[str],
    'currency': NotRequired[str],
    'sort': NotRequired[Literal['best', 'price_asc', 'price_desc', 'distance', 'guest_rating', 'stars_desc', 'stars_asc']],
    'price_type': NotRequired[Literal['per_night', 'total']],
    'stars': NotRequired[str],
    'guest_rating': NotRequired[Literal['3', '3.5', '4', '4.5', '5']],
    'price_min': NotRequired[float],
    'price_max': NotRequired[float],
    'free_cancellation': NotRequired[bool],
    'breakfast_included': NotRequired[bool],
    'accommodation_types': NotRequired[str],
    'amenities': NotRequired[str],
    'meal_plans': NotRequired[str],
    'guest_types': NotRequired[str],
    'room_types': NotRequired[str],
    'chains': NotRequired[str],
    'districts': NotRequired[str],
    'partners': NotRequired[str],
    'labels': NotRequired[str],
    'discounts_only': NotRequired[bool],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

SkyscannerLocalesDefaultParams = TypedDict('SkyscannerLocalesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SkyscannerLocalesTextResponseParams = TypedDict('SkyscannerLocalesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SkyscannerLocalesStreamParams = TypedDict('SkyscannerLocalesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SkyscannerMarketsDefaultParams = TypedDict('SkyscannerMarketsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'locale': NotRequired[str],
}, total=False)

SkyscannerMarketsTextResponseParams = TypedDict('SkyscannerMarketsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'locale': NotRequired[str],
}, total=False)

SkyscannerMarketsStreamParams = TypedDict('SkyscannerMarketsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'locale': NotRequired[str],
}, total=False)

SkyscannerPlaceEntitiesDefaultParams = TypedDict('SkyscannerPlaceEntitiesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'entity_ids': Required[str],
    'locale': NotRequired[str],
}, total=False)

SkyscannerPlaceEntitiesTextResponseParams = TypedDict('SkyscannerPlaceEntitiesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'entity_ids': Required[str],
    'locale': NotRequired[str],
}, total=False)

SkyscannerPlaceEntitiesStreamParams = TypedDict('SkyscannerPlaceEntitiesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'entity_ids': Required[str],
    'locale': NotRequired[str],
}, total=False)

SkyscannerPlacesAutosuggestDefaultParams = TypedDict('SkyscannerPlacesAutosuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'destination': NotRequired[bool],
    'cities_airports_only': NotRequired[bool],
    'market': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

SkyscannerPlacesAutosuggestTextResponseParams = TypedDict('SkyscannerPlacesAutosuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'destination': NotRequired[bool],
    'cities_airports_only': NotRequired[bool],
    'market': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

SkyscannerPlacesAutosuggestStreamParams = TypedDict('SkyscannerPlacesAutosuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'destination': NotRequired[bool],
    'cities_airports_only': NotRequired[bool],
    'market': NotRequired[str],
    'locale': NotRequired[str],
}, total=False)

SkyscannerSavingsGeneratorDestinationsDefaultParams = TypedDict('SkyscannerSavingsGeneratorDestinationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'origin': Required[str],
    'month': Required[Literal['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11']],
    'locale': NotRequired[Literal['en-US', 'fr-FR', 'nl-NL', 'de-DE', 'es-ES', 'it-IT', 'ar-AE', 'en-GB', 'en-CA', 'en-AU', 'ko-KR', 'en-SG', 'en-IN']],
}, total=False)

SkyscannerSavingsGeneratorDestinationsTextResponseParams = TypedDict('SkyscannerSavingsGeneratorDestinationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'origin': Required[str],
    'month': Required[Literal['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11']],
    'locale': NotRequired[Literal['en-US', 'fr-FR', 'nl-NL', 'de-DE', 'es-ES', 'it-IT', 'ar-AE', 'en-GB', 'en-CA', 'en-AU', 'ko-KR', 'en-SG', 'en-IN']],
}, total=False)

SkyscannerSavingsGeneratorDestinationsStreamParams = TypedDict('SkyscannerSavingsGeneratorDestinationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'origin': Required[str],
    'month': Required[Literal['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11']],
    'locale': NotRequired[Literal['en-US', 'fr-FR', 'nl-NL', 'de-DE', 'es-ES', 'it-IT', 'ar-AE', 'en-GB', 'en-CA', 'en-AU', 'ko-KR', 'en-SG', 'en-IN']],
}, total=False)

SkyscannerSavingsGeneratorInsightsDefaultParams = TypedDict('SkyscannerSavingsGeneratorInsightsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'origin': Required[str],
    'destination': Required[str],
    'month': Required[Literal['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11']],
    'locale': NotRequired[Literal['en-US', 'fr-FR', 'nl-NL', 'de-DE', 'es-ES', 'it-IT', 'ar-AE', 'en-GB', 'en-CA', 'en-AU', 'ko-KR', 'en-SG', 'en-IN']],
    'currency': NotRequired[Literal['GBP', 'USD', 'EUR', 'SAR', 'CAD', 'AED', 'KRW', 'SGD', 'INR', 'AUD']],
}, total=False)

SkyscannerSavingsGeneratorInsightsTextResponseParams = TypedDict('SkyscannerSavingsGeneratorInsightsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'origin': Required[str],
    'destination': Required[str],
    'month': Required[Literal['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11']],
    'locale': NotRequired[Literal['en-US', 'fr-FR', 'nl-NL', 'de-DE', 'es-ES', 'it-IT', 'ar-AE', 'en-GB', 'en-CA', 'en-AU', 'ko-KR', 'en-SG', 'en-IN']],
    'currency': NotRequired[Literal['GBP', 'USD', 'EUR', 'SAR', 'CAD', 'AED', 'KRW', 'SGD', 'INR', 'AUD']],
}, total=False)

SkyscannerSavingsGeneratorInsightsStreamParams = TypedDict('SkyscannerSavingsGeneratorInsightsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'origin': Required[str],
    'destination': Required[str],
    'month': Required[Literal['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11']],
    'locale': NotRequired[Literal['en-US', 'fr-FR', 'nl-NL', 'de-DE', 'es-ES', 'it-IT', 'ar-AE', 'en-GB', 'en-CA', 'en-AU', 'ko-KR', 'en-SG', 'en-IN']],
    'currency': NotRequired[Literal['GBP', 'USD', 'EUR', 'SAR', 'CAD', 'AED', 'KRW', 'SGD', 'INR', 'AUD']],
}, total=False)

SkyscannerSavingsGeneratorMonthsDefaultParams = TypedDict('SkyscannerSavingsGeneratorMonthsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'locale': NotRequired[Literal['en-US', 'fr-FR', 'nl-NL', 'de-DE', 'es-ES', 'it-IT', 'ar-AE', 'en-GB', 'en-CA', 'en-AU', 'ko-KR', 'en-SG', 'en-IN']],
}, total=False)

SkyscannerSavingsGeneratorMonthsTextResponseParams = TypedDict('SkyscannerSavingsGeneratorMonthsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'locale': NotRequired[Literal['en-US', 'fr-FR', 'nl-NL', 'de-DE', 'es-ES', 'it-IT', 'ar-AE', 'en-GB', 'en-CA', 'en-AU', 'ko-KR', 'en-SG', 'en-IN']],
}, total=False)

SkyscannerSavingsGeneratorMonthsStreamParams = TypedDict('SkyscannerSavingsGeneratorMonthsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'locale': NotRequired[Literal['en-US', 'fr-FR', 'nl-NL', 'de-DE', 'es-ES', 'it-IT', 'ar-AE', 'en-GB', 'en-CA', 'en-AU', 'ko-KR', 'en-SG', 'en-IN']],
}, total=False)

SkyscannerSavingsGeneratorOriginsDefaultParams = TypedDict('SkyscannerSavingsGeneratorOriginsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'locale': NotRequired[Literal['en-US', 'fr-FR', 'nl-NL', 'de-DE', 'es-ES', 'it-IT', 'ar-AE', 'en-GB', 'en-CA', 'en-AU', 'ko-KR', 'en-SG', 'en-IN']],
}, total=False)

SkyscannerSavingsGeneratorOriginsTextResponseParams = TypedDict('SkyscannerSavingsGeneratorOriginsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'locale': NotRequired[Literal['en-US', 'fr-FR', 'nl-NL', 'de-DE', 'es-ES', 'it-IT', 'ar-AE', 'en-GB', 'en-CA', 'en-AU', 'ko-KR', 'en-SG', 'en-IN']],
}, total=False)

SkyscannerSavingsGeneratorOriginsStreamParams = TypedDict('SkyscannerSavingsGeneratorOriginsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'locale': NotRequired[Literal['en-US', 'fr-FR', 'nl-NL', 'de-DE', 'es-ES', 'it-IT', 'ar-AE', 'en-GB', 'en-CA', 'en-AU', 'ko-KR', 'en-SG', 'en-IN']],
}, total=False)

SkyscannerSavingsGeneratorSettingsDefaultParams = TypedDict('SkyscannerSavingsGeneratorSettingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SkyscannerSavingsGeneratorSettingsTextResponseParams = TypedDict('SkyscannerSavingsGeneratorSettingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SkyscannerSavingsGeneratorSettingsStreamParams = TypedDict('SkyscannerSavingsGeneratorSettingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)
