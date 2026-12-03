# Understanding the contribution certificate of origin

[Version française](DCO.fr.md)

## Scope of this explanation

DCO means *Developer Certificate of Origin*.
This page explains the [DCO document preserved in the repository](DCO.md), without modifying or replacing it.
The official reference is the [Developer Certificate of Origin 1.1](https://developercertificate.org/).
This explanation is not a certified legal translation.
The project uses the DCO rather than a rights assignment agreement, or CLA.

## What the attestation means

With `git commit -s`, the contributor adds `Signed-off-by: Nom <adresse>` to their commit.
They attest to the DCO conditions: the right to submit the work under the stated licence.
They also accept public retention of that attestation.
The words `Nom` and `adresse` are explanatory placeholders, not an identity to copy.

The DCO does not transfer copyright.
It does not authorise automatic blanket relicensing.
A DCO attestation differs from a cryptographic signature on a commit or release.
A cryptographic signature uses keys; `git commit -s` adds attestation text.

## Before attesting

1. Read the [repository document](DCO.md).
2. Read the conditions in the [official DCO 1.1 reference](https://developercertificate.org/).
3. Check your right to submit the contribution under the stated licence.
4. If these conditions are met, add your own attestation with `git commit -s`.

Expected result: the commit contains only an attestation authorised by the person concerned.
Never attest on another person's behalf.
Never add an attestation without their consent.
Attestation contact details are public: consider this before contributing.
