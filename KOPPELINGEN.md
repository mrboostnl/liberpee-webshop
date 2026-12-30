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
  - Wat er nu staat: score 4,8 uit 7.158 reviews (Trustpilot, 30 dec 2026), overal hetzelfde getal. Op de homepage, de productpagina en bij de vergelijking staan echte, recente reviews, elk gelinkt naar de eigen review op Trustpilot (naam ingekort tot voornaam en initiaal).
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

## Conversie-update (dec 2026, op basis van de e-commerce-checklist)
- **Aantal-keuze op de productpagina**: 1 stuk, 2 stuks (zakje cadeau) of 3 stuks, in de gekozen kleur. 2 stuks gaat als `duo` in de tas, 3 stuks als `family`. In Shopify: bundels als eigen producten of via een bundel-app (bijv. Shopify Bundles), met de kleur als variant. Prijzen zijn gewoon de optelsom, er zit geen korting in.
- **Vertrouwen onder de koopknop**: DPD en levertijd, verzendkosten vooraf (€4,50 NL), service-belofte en dezelfde betaalicoontjes als in de tas en de footer. Verzendinfo staat volledig op de pagina, zonder link weg.
- **Vergelijking**: Liberpee naast siliconen en papieren plastuiten. Graag door de klant laten bevestigen dat ze achter deze vergelijking staan.
- **Aankondigingsbalk**: wisselt elke 4,5 seconde tussen gratis verzending, het cadeauzakje en de Radar-test; op mobiel ook de Trustpilot-score. Elk bericht is klikbaar.
- **Nieuwsbrief**: inschrijven op de homepage, in de footer van elke pagina en in een pop-up (na 8 seconden of als je de pagina wilt verlaten; weggeklikt = 3 dagen rust, ingeschreven = nooit meer; nooit op checkout, bij de cookiemelding of in de tas). Bekijken via `#nieuwsbrief-preview`.
  - **Let op, beslissing van de klant nodig**: de beloning is nu "elke maand verloten we drie Duo's". Dat is geen korting, maar wel een winactie die Liberpee moet willen en kunnen uitvoeren (plus actievoorwaarden). Alternatief zonder winactie: "als eerste de nieuwe kleuren".
  - Koppeling: Klaviyo of Shopify Email, met een aparte bron-tag per formulier (pop-up, footer, home, checkout) zodat je ziet welke het beste werkt.
- **Seizoenshero**: `window.LP_SEASON` (vlak boven de missie-sectie) zet een campagne in de hero: titel, tekst, knop, link en eventueel video. `null` = de vaste hero. In Shopify wordt dit een sectie die de klant zelf vult.
- **Mails in huisstijl** (map `emails/`, voorbeeld op `/emails/`):
  - `bestelbevestiging.liquid` en `verzonden.liquid`: plakken in Shopify > Instellingen > Meldingen. Upload `liberpee-logo-bordeaux.png` en alle bestanden uit `emails/img/` (foto's, social-icoontjes, Trustpilot-sterren) bij Inhoud > Bestanden (zelfde bestandsnamen), de templates halen ze daar op.
  - `review-verzoek.html`: voor de flow in Klaviyo of Shopify Flow/Email.
  - Wijzigen: pas `emails/build_emails.py` aan en draai `python3 emails/build_emails.py`.
- **Flows om in te richten** (Klaviyo of Shopify Email):
  1. Welkom na inschrijving: bevestiging en de oefentip.
  2. Reviewverzoek 10 dagen na bezorging, met een link naar Trustpilot. Of Trustpilot automatische uitnodigingen aanzetten.
  3. "Geef er één cadeau" na 30 dagen: een Liberpee voor je vriendin, zus of dochter.
  4. Verlaten winkelwagen na 1 uur en na 24 uur, zonder korting, wel met reviews en de verzendinfo.
  5. Extra opbergzakje of nieuwe kleur na 90 dagen.
  Liberpee is herbruikbaar, dus geen bijbestel-flow of abonnement.
- **QR-code op het uitlegkaartje** in het doosje: naar de Trustpilot-reviewpagina, met een eigen UTM zodat je ziet hoeveel reviews uit het kaartje komen. Meenemen in de verpakkingsronde.
- **Shop Pay**: aanzetten bij Shopify Payments. Staat al als eerste knop in de checkout.
- **A/B-testen na livegang**: met een app als Intelligems of Shoplift. Eerst testen: de aantal-keuze (wel of niet een label), de beloning in de pop-up en de volgorde van de aankondigingsbalk. Telkens één week, één verschil.

## Nog laten nakijken
- **Vertalingen**: alle EN/DE/FR/ES/IT-teksten zijn concept. Laat ze nakijken door native speakers, vooral de productclaims, de klantenservice-teksten en de plaswijzer.
- **Alleen Nederlands**: de privacy policy, de algemene voorwaarden en de verhalen zijn bewust alleen Nederlands. Een juridische vertaling hoort niet machinaal.
- **Conceptproducten**: de producten Cadeaudoosje (€2,95), De Duo, Familiepakket en Alle negen staan niet op liberpee.com. Prijzen en assortiment nog laten bevestigen.
- **België**: staat nu op Nederlands. Frans voor België kan later als extra optie.
