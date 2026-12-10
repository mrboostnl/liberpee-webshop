# Liberpee webshop: wat nog gekoppeld of nagekeken moet worden

## Waar staat wat (in de bron)
- **Plaswijzer**: alle vragen, antwoorden, adviezen en de teksten van het e-mailformulier staan in het object `PLASWIJZER`, dat bovenaan in het plaswijzer-script staat. Elke tekst heeft per taal een waarde: nl, en, de, fr, es, it.
- **Vertalingen**: staan in `i18n-dict.tsv`, met per regel de Nederlandse bron en daarna EN, DE, FR, ES en IT. Het buildscript maakt hier `window.LP_DICT` van.
- **Gratis-verzendingsdrempel**: `SHOP_CFG.freeShippingThreshold = 50` (één plek). Dit is alleen de drempel voor de weergave. Het echte verzendtarief komt uit Shopify.
- **Voorraad per kleur**: `window.LP_STOCK = { groen: false }` zet een variant op uitverkocht. Later vult Shopify dit met `variant.available`.
- **Verhalen en verkooppunten**: `window.LP_POSTS` (29 blogartikelen) en `window.LP_STORES` (203 verkooppunten). Beide zijn overgenomen van liberpee.com.

## Afhankelijk van Shopify of een andere koppeling
- **Checkout**: de knop "Direct afrekenen" is nog een demo. Nodig: Shopify cart/checkout (Storefront API of theme-cart).
- **Valuta en markten**: een taalwissel verandert de prijs bewust niet. De bedragnotatie volgt wel de taal (€19,95 of 19,95 €). Vaste prijzen per markt, bijvoorbeeld £19,95, komen uit Shopify Markets.
- **Back-in-stock**: de uitverkocht-status werkt al in het ontwerp: knoppen staan uit, er komt een melding en de swatch wordt doorgestreept. Nodig: een app als Klaviyo Back in Stock of Shopify Flow, plus een formulier per variant.
- **Trustpilot**:
  - Wat er nu staat: score 4,8, 364 reviews, en echte reviews van de productpagina-widget, gelinkt naar het Trustpilot-profiel.
  - Wat er nodig is voor live cijfers: een Trustpilot TrustBox (business unit ID en template IDs) of de Trustpilot Shopify-app.
- **E-mail plaswijzer**: staat standaard uit (`PLASWIJZER.email.enabled = false`). Bekijken kan via `#plaswijzer-preview`. Nodig: een koppeling met Klaviyo of Shopify Email, en opt-in-tekst voor de privacyverklaring.
- **Verhalen-foto's**: worden nu vanaf liberpee.com geladen (hotlink). Bij de migratie overzetten naar Shopify Files.
- **Storefinder**: kaart met Leaflet en CARTO-tiles. Data is overgenomen uit Agile Store Locator. Later onderbrengen in Shopify metaobjects.

## Nog laten nakijken
- **Vertalingen**: alle EN/DE/FR/ES/IT-teksten zijn concept. Laat ze nakijken door native speakers, vooral de productclaims, de klantenservice-teksten en de plaswijzer.
- **Alleen Nederlands**: de privacy policy, de algemene voorwaarden en de verhalen zijn bewust alleen Nederlands. Een juridische vertaling hoort niet machinaal.
- **Conceptproducten**: de producten Cadeaudoosje (€2,95), De Duo, Familiepakket en Alle negen staan niet op liberpee.com. Prijzen en assortiment nog laten bevestigen.
- **België**: staat nu op Nederlands. Frans voor België kan later als extra optie.
