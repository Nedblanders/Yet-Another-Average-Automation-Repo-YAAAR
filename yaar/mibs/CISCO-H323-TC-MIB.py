# SNMP MIB module (CISCO-H323-TC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-H323-TC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:29:24 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoH323TCMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 41)
)
if mibBuilder.loadTexts:
    ciscoH323TCMIB.setRevisions(
        ("1998-10-09 12:00",
         "2000-03-10 00:00")
    )
if mibBuilder.loadTexts:
    ciscoH323TCMIB.setLastUpdated("200003100000Z")
if mibBuilder.loadTexts:
    ciscoH323TCMIB.setOrganization("Cisco Systems, Inc")
if mibBuilder.loadTexts:
    ciscoH323TCMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: h323-support@cisco.com")
if mibBuilder.loadTexts:
    ciscoH323TCMIB.setDescription("The MIB Module defines a common set of Textual Conventions used in mib modules supporting ITU-T H.323.0 and ITU-T H.225.0 Recommendations.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CgkIA5String(TextualConvention, OctetString):
    status = "current"
    displayHint = "128a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 128),
    )

    if mibBuilder.loadTexts:
        description = "Corresponds to an IA5String."


class CgkE164String(TextualConvention, OctetString):
    status = "current"
    displayHint = "128a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 128),
    )

    if mibBuilder.loadTexts:
        description = "An IA5String limited to the character set '0123456789*#,.' "


class CgkTAddressTag(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("other", 0),
          ("ipv4", 1),
          ("ipv6", 2),
          ("ipx", 3),
          ("nsap", 4))
    )

    if mibBuilder.loadTexts:
        description = "A tag to identify the type of the transport address contained in the TAddress data type. The values correlate to the TransportAddress defined in the H.225.0 V2 ITU protocol specification. The tag indicates how to interpret the value of a TAddress data type defined in this specification. All TAddress values are in network byte order TAddress size TAddress contents ipv4 6 octets IPv4 (4 octets), port (2 octets) ipv6 18 IPv6 (16), port (2) ipx 12 net (4), node (6), port (2) nsap 1-20 nsap(1-20) netbios 16 netbios(16) "


class CgkNAddressTag(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("other", 0),
          ("ipv4", 1),
          ("ipv6", 2),
          ("ipx", 3),
          ("nsap", 4))
    )

    if mibBuilder.loadTexts:
        description = "A tag to identify the type of the network address contained in the CgkNAddress textual convention defined in this specification. All CgkNAddress values are in network byte order. NAddress size ipv4 4 octets ipv6 16 ipx 10 net (4), node (6) nsap 1-20 nsap(1-20) "


class CgkNAddress(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 128),
    )

    if mibBuilder.loadTexts:
        description = "Denotes a network address. An object defined with this syntax must have a corresponding CgkNAddressTag object which identifies the actual size and type."


class CgkGlobalIdentifier(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(16, 16),
    )
    fixed_length = 16

    if mibBuilder.loadTexts:
        description = "A 16 octet field containing a unique identifier. The identifier contains the following fields: 60 bit nanosecond time (octets 0-6, low 4 bits of octet 7) 4 bit version (hi 4 bits of octet 7) 3 octet 0 (a variant field) 1 octet hi 2bits 0, low 6bits clock sequence. 6 octet MAC Address See Reference for generation of this value. "
    if mibBuilder.loadTexts:
        reference = "ITU-T H225.0, Version 2 section 7.6"


class CgkAliasTag(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("other", 0),
          ("e164", 1),
          ("h323Id", 2),
          ("urlId", 3),
          ("transportId", 4),
          ("emailId", 5),
          ("partyNumber", 6))
    )

    if mibBuilder.loadTexts:
        description = "A tag to identify the type of the Alias address contained in the CgkAliasAddress data type. The values correlate to the AliasAddress defined in the H.225.0 V2 ITU protocol specification. The tag indicates how to interpret the value of an AliasAddress data type defined in that specification. AliasAddress contents other unknown e164 CgkE164String h323Id CgkUtf8String urlId CgkIA5String containing a URL transportId CgkTAddressTag, TAddress emailId CgkIA5String containing e-mail address partyNumber contains PartyNumber (E164String) "


class CgkAliasAddress(TextualConvention, OctetString):
    status = "current"
    displayHint = "512a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 512),
    )

    if mibBuilder.loadTexts:
        description = "A data type corresponding to AliasAddress defined in H.225.0. The value of an object of this type has the syntax and symantics identified by CgkAliasTag. An object defined as CgkAliasAddress must have a corresponding CgkAliasTag object."
    if mibBuilder.loadTexts:
        reference = "ITU-T H225.0 Version 2 ANNEX H - H.225.0 Message Syntax (ASN.1)"


class CgkEndpointID(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 128),
    )

    if mibBuilder.loadTexts:
        description = "A CgkUtf8String corresponding to EndpointIdentifer defined in H.225."
    if mibBuilder.loadTexts:
        reference = "ITU-T H225.0 Version 2 ANNEX H - H.225.0 Message Syntax (ASN.1)"


class CgkGatekeeperID(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 128),
    )

    if mibBuilder.loadTexts:
        description = "A CgkUtf8String corresponding to GatekeeperIdentifier defined in H.225."
    if mibBuilder.loadTexts:
        reference = "ITU-T H225.0 Version 2 ANNEX H - H.225.0 Message Syntax (ASN.1)"


# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-H323-TC-MIB",
    **{"CgkIA5String": CgkIA5String,
       "CgkE164String": CgkE164String,
       "CgkTAddressTag": CgkTAddressTag,
       "CgkNAddressTag": CgkNAddressTag,
       "CgkNAddress": CgkNAddress,
       "CgkGlobalIdentifier": CgkGlobalIdentifier,
       "CgkAliasTag": CgkAliasTag,
       "CgkAliasAddress": CgkAliasAddress,
       "CgkEndpointID": CgkEndpointID,
       "CgkGatekeeperID": CgkGatekeeperID,
       "ciscoH323TCMIB": ciscoH323TCMIB}
)
