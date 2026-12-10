# Liberpee webshop: wat nog gekoppeld of nagekeken moet worden

## Waar staat wat (in de bron)
- **Plaswijzer**: alle vragen, antwoorden, adviezen en de teksten van het e-mailformulier staan in het object `PLASWIJZER`, dat bovenaan in het plaswijzer-script staat. Elke tekst heeft per taal een waarde: nl, en, de, fr, es, it.
- **Vertalingen**: staan in `i18n-dict.tsv`, met per regel de Nederlandse bron en daarna EN, DE, FR, ES en IT. Het buildscript maakt hier `window.LP_DICT` van.
- **Gratis-verzendingsdrempel**: `SHOP_CFG.freeShippingThreshold = 50` (één plek). Dit is alleen de drempel voor de weergave. Het echte verzendtarief komt uit Shopify.
- **Voorraad per kleur**: `window.LP_STOCK = { groen: false }` zet een variant op uitverkocht. Later vult Shopify dit met `variant.available`.
- **Verhalen en verkooppunten**: `window.LP_POSTS` (29 blogartikelen) en `window.LP_STORES` (203 verkooppunten). Beide zijn overgenomen van liberpee.com.

## Afhankelijk van Shopify of een andere koppeling
- **Checkout**: "Direct afrekenen" opent nu de demo-checkout (`#checkout`) en de bedankpagina (`#bedankt`). Live wordt dit de Shopify-checkout. Zie het blok Checkout hieronder.
- **Valuta en markten**: een taalwissel verandert de prijs bewust niet. De bedragnotatie volgt wel de taal (€19,95 of 19,95 €). Vaste prijzen per markt, bijvoorbeeld £19,95, komen uit Shopify Markets.
- **Back-in-stock**: de uitverkocht-status werkt al in het ontwerp: knoppen staan uit, er komt een melding en de swatch wordt doorgestreept. Nodig: een app als Klaviyo Back in Stock of Shopify Flow, plus een formulier per variant.
- **Trustpilot**:
  - Wat er nu staat: score 4,8, 364 reviews, en echte reviews van de productpagina-widget, gelinkt naar het Trustpilot-profiel.
  - Wat er nodig is voor live cijfers: een Trustpilot TrustBox (business unit ID en template IDs) of de Trustpilot Shopify-app.
- **E-mail plaswijzer**: staat standaard uit (`PLASWIJZER.email.enabled = false`). Bekijken kan via `#plaswijzer-preview`. Nodig: een koppeling met Klaviyo of Shopify Email, en opt-in-tekst voor de privacyverklaring.
- **Verhalen-foto's**: alleen eigen lifestylefoto's uit `assets/photo`, geen studiofoto's van het product. Bij de migratie per artikel de juiste foto kiezen in Shopify Files.
- **Storefinder**: kaart met Leaflet en CARTO-tiles. Data is overgenomen uit Agile Store Locator. Later onderbrengen in Shopify metaobjects.

## Productfoto's
- Per kleur negen renders (vrijstaand) in `assets/pf/{kleur}/1-9.webp`, duimnagels `t1-t9.webp`, en drie met kleurachtergrond `c7-c9.webp`. Lila heet in de code `pastel`, Aqua heet `turquoise`.
- Volgorde: 1 schuin van voren, 2 boven, 3 opzij, 4 voren, 5 achter, 6 onder, 7 schuin van achteren, 8 detail opening, 9 detail tuit.
- In Shopify: de negen vrijstaande foto's als variant-afbeeldingen per kleur (in deze volgorde). De kaartfoto's (`{kleur}_h`) komen uit foto 1, de zijfoto (`{kleur}_a`) uit foto 3.
- De originele PNG's (2000 x 2000) blijven de bron; de site gebruikt WebP van 1400 px.

## Zoeken en account
- **Zoeken** (vergrootglas, ook met de toets /): zoekt nu in de site zelf, dus kleuren en producten, de 29 verhalen en de pagina's. Live: Shopify Predictive Search API voor producten, de verhalen als blogartikelen in Shopify.
- **Account** (poppetje): volgt de nieuwe Shopify-klantaccounts. Je logt in met je e-mailadres en een eenmalige code van zes cijfers, zonder wachtwoord. Shop Pay-inloggen zit daar standaard bij. De bestellingen en gegevens in de demo zijn voorbeeldinhoud. Live opent dit de Shopify-accountpagina's (Customer Account API).

## Checkout (Shopify)
De demo volgt de vaste opbouw van Shopify Checkout, zodat er niets in staat wat straks niet kan:
snel afrekenen (Shop Pay, PayPal, Apple Pay), contact, bezorging, verzendmethode, betaling, factuuradres en het overzicht. Op mobiel klapt het overzicht bovenaan open, net als bij Shopify.

**Wat op elk Shopify-abonnement kan (checkout-editor):** logo, kleuren, lettertype, achtergrond, kleur van het overzichtsblok.
**Wat alleen met Shopify Plus kan (CheckoutBranding API en checkout-extensies):** hoekafronding van velden en knoppen (vaste waarden: geen, klein, normaal, groot), eigen lettertypes uploaden, extra blokken tussen de stappen.
**Wat in Shopify Checkout niet kan:** de organische, licht imperfecte vormen, de getekende knop, eigen animaties en een eigen volgorde van de velden. Shopify tekent de checkout zelf.

Gevolg: de demo laat de huisstijl volledig zien. Live komt de checkout zo dicht mogelijk in de buurt met: Inter Tight, de bordeaux en roze kleuren, crème achtergrond, logo, en (op Plus) kleine hoekafronding. De winkelwagen-drawer, de bedankpagina-inhoud en de rest van de site blijven wel volledig in huisstijl.

**Instellen in Shopify:**
- Verzending (Instellingen > Verzending): DPD via Sendcloud. NL €4,50, BE €5,50 (uit de huidige klantenservice-tekst). DE €6,95 en overige landen €9,95 zijn aannames, graag bevestigen. Gratis vanaf €50 binnen Benelux en Duitsland.
- DPD Pickup-punten: niet standaard in Shopify, nodig is de Sendcloud- of DPD-app.
- Betalen (Instellingen > Betalingen): Shopify Payments of Mollie. Volgorde per land: NL iDEAL eerst, BE Bancontact eerst, AT EPS. Giropay en SOFORT bestaan niet meer als losse methode (Sofort valt onder Klarna), die vallen dus weg ten opzichte van liberpee.com.
- Adresvelden: de demo volgt de Nederlandse Shopify-volgorde (land, naam, straat en huisnummer, toevoeging, postcode, plaats, telefoon). Shopify vult adressen aan tijdens het typen. Een echte postcode-huisnummer-check is alleen mogelijk met Plus of een adres-app.
- Cadeaubonnen: Shopify-cadeaukaarten. Er is bewust geen kortingscodeveld (geen kortingen, wel iets extra's).

## Nog laten nakijken
- **Vertalingen**: alle EN/DE/FR/ES/IT-teksten zijn concept. Laat ze nakijken door native speakers, vooral de productclaims, de klantenservice-teksten en de plaswijzer.
- **Alleen Nederlands**: de privacy policy, de algemene voorwaarden en de verhalen zijn bewust alleen Nederlands. Een juridische vertaling hoort niet machinaal.
- **Conceptproducten**: de producten Cadeaudoosje (€2,95), De Duo, Familiepakket en Alle negen staan niet op liberpee.com. Prijzen en assortiment nog laten bevestigen.
- **België**: staat nu op Nederlands. Frans voor België kan later als extra optie.
