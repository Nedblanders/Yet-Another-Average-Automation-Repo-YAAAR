# SNMP MIB module (LISP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\LISP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:43:01 2026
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

(AddressFamilyNumbers,) = mibBuilder.importSymbols(
    "IANA-ADDRESS-FAMILY-NUMBERS-MIB",
    "AddressFamilyNumbers")

(MplsL3VpnName,) = mibBuilder.importSymbols(
    "MPLS-L3VPN-STD-MIB",
    "MplsL3VpnName")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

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
 iso,
 mib_2) = mibBuilder.importSymbols(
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
    "iso",
    "mib-2")

(DisplayString,
 PhysAddress,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

lispMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 220)
)
if mibBuilder.loadTexts:
    lispMIB.setRevisions(
        ("2013-10-21 00:00",)
    )
if mibBuilder.loadTexts:
    lispMIB.setLastUpdated("201310210000Z")
if mibBuilder.loadTexts:
    lispMIB.setOrganization("IETF Locator/ID Separation Protocol (LISP) Working Group")
if mibBuilder.loadTexts:
    lispMIB.setContactInfo("Email: lisp@ietf.org WG charter: http://datatracker.ietf.org/wg/lisp/charter/")
if mibBuilder.loadTexts:
    lispMIB.setDescription("This MIB module contains managed objects to support monitoring devices that support the Locator/ID Separation Protocol (LISP). Copyright (c) 2013 IETF Trust and the persons identified as authors of the code. All rights reserved. Redistribution and use in source and binary forms, with or without modification, is permitted pursuant to, and subject to the license terms contained in, the Simplified BSD License set forth in Section 4.c of the IETF Trust's Legal Provisions Relating to IETF Documents (http://trustee.ietf.org/license-info).")


# Types definitions


# TEXTUAL-CONVENTIONS



class LispAddressType(TextualConvention, OctetString):
    status = "current"
    displayHint = "39a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 39),
    )

    if mibBuilder.loadTexts:
        description = "LISP architecture can be applied to a wide variety of address-families. This textual-convention is a generalization for representing addresses belonging to those address-families. For convenience, this document refers to any such address as a LISP address. LispAddressType textual-convention consists of the following four-tuple: 1. IANA Address Family Number: A field of length 2 octets, whose value is of the form following the assigned AddressFamilyNumbers textual-convention described in IANA-ADDRESS-FAMILY-NUMBERS-MIB DEFINITIONS, available from http://www.iana.org/assignments/ianaaddressfamilynumbers-mib. The enumerations are also listed in [IANA]. Note that this list of address family numbers is maintained by IANA. 2. Length of LISP address: A field of length 1 octet, whose value indicates the octet-length of the next (third) field of this LispAddressType four-tuple. 3. LISP address: A field of variable length as indicated in the previous (second) field, whose value is an address of the IANA Address Family indicated in the first field of this LispAddressType four-tuple. Note that any of the IANA Address Families can be represented. Particularly when the address family is LISP Canonical Address Format (LCAF) with IANA-assigned Address Family Number 16387, then the first octet of this field indicates the LCAF type, and the rest of this field is same as the encoding format of the LISP Canonical Address after the length field, as defined in LCAF document. 4. Mask-length of address: A field of length 1 octet, whose value is the mask-length to be applied to the LISP address specified in the previous (third) field. To illustrate the use of this object, consider the LISP MIB Object below titled lispMapCacheEntry. This object begins with the following entities: lispMapCacheEntry ::= SEQUENCE { lispMapCacheEidLength INTEGER, lispMapCacheEid LispAddressType, ... [skip] ... Example 1: Suppose that the IPv4 EID-Prefix stored is 192.0.2.0/24. In this case, the values within lispMapCacheEntry would be: lispMapCacheEidLength = 8 lispMapCacheEid = 1, 4, 192.0.2.0, 24 ... [skip] ... where 8 is the total length in octets of the next object (lispMapCacheEID of type LispAddressType). Then, the value 1 indicates the IPv4 AF (per the IANA-ADDRESS-FAMILY-NUMBERS-MIB), the value 4 indicates that the AF is 4 octets in length, 192.0.2.0 is the IPv4 address, and the value 24 is the mask-length in bits. Note that the lispMapCacheEidLength value of 8 is used to compute the length of the fourth (last) field in lispMapCacheEid to be 1 octet -- as computed by 8 - (2 + 1 + 4) = 1. Example 2: Suppose that the IPv6 EID-Prefix stored is 2001:db8:a::/48. In this case, the values within lispMapCacheEntry would be: lispMapCacheEidLength = 20 lispMapCacheEid = 2, 16, 2001:db8:a::, 48 ... [skip] ... where 20 is the total length in octets of the next object (lispMapCacheEID of type LispAddressType). Then, the value 2 indicates the IPv6 AF (per the IANA-ADDRESS-FAMILY-NUMBERS-MIB), the value 16 indicates that the AF is 16 octets in length, 2001:db8:a:: is the IPv6 address, and the value 48 is the mask-length in bits. Note that the lispMapCacheEidLength value of 20 is used to compute the length of the fourth (last) field in lispMapCacheEid to be 1 octet -- as computed by 20 - (2 + 1 + 16) = 1. Example 3: As an example where LCAF is used, suppose that the IPv4 EID-Prefix stored is 192.0.2.0/24 and it is part of LISP Instance ID 101. In this case, the values within lispMapCacheEntry would be: lispMapCacheEidLength = 14 lispMapCacheEid = 16387, 10, 2, 101, 1, 192.0.2.0, 24 ... [skip] ... where 14 is the total length in octets of the next object (lispMapCacheEID of type LispAddressType). Then, the value 16387 indicates the LCAF AF (see the IANA-ADDRESS-FAMILY-NUMBERS-MIB), the value 10 indicates that the LCAF AF is 10 octets in length in this case, 2 indicates that LCAF Type 2 encoding is used (see the LCAF document), 101 gives the Instance ID, 1 gives the AFI (per the IANA-ADDRESS-FAMILY-NUMBERS-MIB) for an IPv4 address, 192.0.2.0 is the IPv4 address, and 24 is the mask-length in bits. Note that the lispMapCacheEidLength value of 14 octets is used to compute the length of the last field in lispMapCacheEid to be 1 octet -- as computed by 14 - (2 + 1 + 1 + 3 + 2 + 4) = 1. Note: all LISP header formats and locations of specific flags, bits, and fields are as given in the base LISP references of RFC 6830, RFC 6832, and RFC 6833."
    if mibBuilder.loadTexts:
        reference = "RFC 6830, Section 14.2 and LISP Canonical Address Format (LCAF), Work in Progress, March 2013."


# MIB Managed Objects in the order of their OIDs

_LispObjects_ObjectIdentity = ObjectIdentity
lispObjects = _LispObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 220, 1)
)
_LispFeaturesTable_Object = MibTable
lispFeaturesTable = _LispFeaturesTable_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 1)
)
if mibBuilder.loadTexts:
    lispFeaturesTable.setStatus("current")
if mibBuilder.loadTexts:
    lispFeaturesTable.setReference("RFC 6830, Section 4, Section 5.5., Section 6.3.")
if mibBuilder.loadTexts:
    lispFeaturesTable.setDescription("This table represents the ON/OFF status of the various LISP features that can be enabled on LISP devices.")
_LispFeaturesEntry_Object = MibTableRow
lispFeaturesEntry = _LispFeaturesEntry_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 1, 1)
)
lispFeaturesEntry.setIndexNames(
    (0, "LISP-MIB", "lispFeaturesInstanceID"),
    (0, "LISP-MIB", "lispFeaturesAddressFamily"),
)
if mibBuilder.loadTexts:
    lispFeaturesEntry.setStatus("current")
if mibBuilder.loadTexts:
    lispFeaturesEntry.setDescription("An entry (conceptual row) in the lispFeaturesTable.")


class _LispFeaturesInstanceID_Type(Unsigned32):
    """Custom type lispFeaturesInstanceID based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_LispFeaturesInstanceID_Type.__name__ = "Unsigned32"
_LispFeaturesInstanceID_Object = MibTableColumn
lispFeaturesInstanceID = _LispFeaturesInstanceID_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 1, 1, 1),
    _LispFeaturesInstanceID_Type()
)
lispFeaturesInstanceID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispFeaturesInstanceID.setStatus("current")
if mibBuilder.loadTexts:
    lispFeaturesInstanceID.setDescription("This represents the Instance ID of the LISP header. An Instance ID in the LISP address encoding helps uniquely identify the AFI-based address space to which a given EID belongs. Its default value is 0.")
_LispFeaturesAddressFamily_Type = AddressFamilyNumbers
_LispFeaturesAddressFamily_Object = MibTableColumn
lispFeaturesAddressFamily = _LispFeaturesAddressFamily_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 1, 1, 2),
    _LispFeaturesAddressFamily_Type()
)
lispFeaturesAddressFamily.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispFeaturesAddressFamily.setStatus("current")
if mibBuilder.loadTexts:
    lispFeaturesAddressFamily.setDescription("The IANA Address Family Number of destination address of packets that this LISP device is enabled to process.")
_LispFeaturesItrEnabled_Type = TruthValue
_LispFeaturesItrEnabled_Object = MibTableColumn
lispFeaturesItrEnabled = _LispFeaturesItrEnabled_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 1, 1, 3),
    _LispFeaturesItrEnabled_Type()
)
lispFeaturesItrEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispFeaturesItrEnabled.setStatus("current")
if mibBuilder.loadTexts:
    lispFeaturesItrEnabled.setDescription("Indicates the status of ITR role on this device. If this object is true, then the ITR feature is enabled.")
_LispFeaturesEtrEnabled_Type = TruthValue
_LispFeaturesEtrEnabled_Object = MibTableColumn
lispFeaturesEtrEnabled = _LispFeaturesEtrEnabled_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 1, 1, 4),
    _LispFeaturesEtrEnabled_Type()
)
lispFeaturesEtrEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispFeaturesEtrEnabled.setStatus("current")
if mibBuilder.loadTexts:
    lispFeaturesEtrEnabled.setDescription("Indicates the status of ETR role on this device. If this object is true, then the ETR feature is enabled.")
_LispFeaturesProxyItrEnabled_Type = TruthValue
_LispFeaturesProxyItrEnabled_Object = MibTableColumn
lispFeaturesProxyItrEnabled = _LispFeaturesProxyItrEnabled_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 1, 1, 5),
    _LispFeaturesProxyItrEnabled_Type()
)
lispFeaturesProxyItrEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispFeaturesProxyItrEnabled.setStatus("current")
if mibBuilder.loadTexts:
    lispFeaturesProxyItrEnabled.setDescription("Indicates the status of Proxy-ITR role on this device. If this object is true, then the Proxy-ITR feature is enabled.")
_LispFeaturesProxyEtrEnabled_Type = TruthValue
_LispFeaturesProxyEtrEnabled_Object = MibTableColumn
lispFeaturesProxyEtrEnabled = _LispFeaturesProxyEtrEnabled_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 1, 1, 6),
    _LispFeaturesProxyEtrEnabled_Type()
)
lispFeaturesProxyEtrEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispFeaturesProxyEtrEnabled.setStatus("current")
if mibBuilder.loadTexts:
    lispFeaturesProxyEtrEnabled.setDescription("Indicates the status of Proxy-ETR role on this device. If this object is true, then the Proxy-ETR feature is enabled.")
_LispFeaturesMapServerEnabled_Type = TruthValue
_LispFeaturesMapServerEnabled_Object = MibTableColumn
lispFeaturesMapServerEnabled = _LispFeaturesMapServerEnabled_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 1, 1, 7),
    _LispFeaturesMapServerEnabled_Type()
)
lispFeaturesMapServerEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispFeaturesMapServerEnabled.setStatus("current")
if mibBuilder.loadTexts:
    lispFeaturesMapServerEnabled.setDescription("Indicates the status of Map Server role on this device. If this object is true, then the Map-Server feature is enabled.")
_LispFeaturesMapResolverEnabled_Type = TruthValue
_LispFeaturesMapResolverEnabled_Object = MibTableColumn
lispFeaturesMapResolverEnabled = _LispFeaturesMapResolverEnabled_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 1, 1, 8),
    _LispFeaturesMapResolverEnabled_Type()
)
lispFeaturesMapResolverEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispFeaturesMapResolverEnabled.setStatus("current")
if mibBuilder.loadTexts:
    lispFeaturesMapResolverEnabled.setDescription("Indicates the status of Map Resolver role on this device. If this object is true, then Map-Resolver feature is enabled.")
_LispFeaturesMapCacheSize_Type = Unsigned32
_LispFeaturesMapCacheSize_Object = MibTableColumn
lispFeaturesMapCacheSize = _LispFeaturesMapCacheSize_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 1, 1, 9),
    _LispFeaturesMapCacheSize_Type()
)
lispFeaturesMapCacheSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispFeaturesMapCacheSize.setStatus("current")
if mibBuilder.loadTexts:
    lispFeaturesMapCacheSize.setDescription("Size of EID-to-RLOC map-cache on this device.")
_LispFeaturesMapCacheLimit_Type = Unsigned32
_LispFeaturesMapCacheLimit_Object = MibTableColumn
lispFeaturesMapCacheLimit = _LispFeaturesMapCacheLimit_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 1, 1, 10),
    _LispFeaturesMapCacheLimit_Type()
)
lispFeaturesMapCacheLimit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispFeaturesMapCacheLimit.setStatus("current")
if mibBuilder.loadTexts:
    lispFeaturesMapCacheLimit.setDescription("Maximum permissible entries in EID-to-RLOC map-cache on this device.")
_LispFeaturesEtrMapCacheTtl_Type = Unsigned32
_LispFeaturesEtrMapCacheTtl_Object = MibTableColumn
lispFeaturesEtrMapCacheTtl = _LispFeaturesEtrMapCacheTtl_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 1, 1, 11),
    _LispFeaturesEtrMapCacheTtl_Type()
)
lispFeaturesEtrMapCacheTtl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispFeaturesEtrMapCacheTtl.setStatus("current")
if mibBuilder.loadTexts:
    lispFeaturesEtrMapCacheTtl.setDescription("The stored Record TTL of the EID-to-RLOC map record in the map-cache.")
_LispFeaturesRlocProbeEnabled_Type = TruthValue
_LispFeaturesRlocProbeEnabled_Object = MibTableColumn
lispFeaturesRlocProbeEnabled = _LispFeaturesRlocProbeEnabled_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 1, 1, 12),
    _LispFeaturesRlocProbeEnabled_Type()
)
lispFeaturesRlocProbeEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispFeaturesRlocProbeEnabled.setStatus("current")
if mibBuilder.loadTexts:
    lispFeaturesRlocProbeEnabled.setDescription("Indicates the status of RLOC-Probing feature on this device. If this object is true, then this feature is enabled.")
_LispFeaturesEtrAcceptMapDataEnabled_Type = TruthValue
_LispFeaturesEtrAcceptMapDataEnabled_Object = MibTableColumn
lispFeaturesEtrAcceptMapDataEnabled = _LispFeaturesEtrAcceptMapDataEnabled_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 1, 1, 13),
    _LispFeaturesEtrAcceptMapDataEnabled_Type()
)
lispFeaturesEtrAcceptMapDataEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispFeaturesEtrAcceptMapDataEnabled.setStatus("current")
if mibBuilder.loadTexts:
    lispFeaturesEtrAcceptMapDataEnabled.setDescription("Indicates the status of accepting piggybacked mapping data received in a map-request on this device. If this object is true, then this device accepts piggybacked mapping data.")
_LispFeaturesEtrAcceptMapDataVerifyEnabled_Type = TruthValue
_LispFeaturesEtrAcceptMapDataVerifyEnabled_Object = MibTableColumn
lispFeaturesEtrAcceptMapDataVerifyEnabled = _LispFeaturesEtrAcceptMapDataVerifyEnabled_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 1, 1, 14),
    _LispFeaturesEtrAcceptMapDataVerifyEnabled_Type()
)
lispFeaturesEtrAcceptMapDataVerifyEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispFeaturesEtrAcceptMapDataVerifyEnabled.setStatus("current")
if mibBuilder.loadTexts:
    lispFeaturesEtrAcceptMapDataVerifyEnabled.setDescription("Indicates the status of verifying accepted piggybacked mapping data received in a map-request on this device. If this object is true, then this device verifies accepted piggybacked mapping data.")


class _LispFeaturesRouterTimeStamp_Type(TimeStamp):
    """Custom type lispFeaturesRouterTimeStamp based on TimeStamp"""
    defaultValue = 0


_LispFeaturesRouterTimeStamp_Type.__name__ = "TimeStamp"
_LispFeaturesRouterTimeStamp_Object = MibTableColumn
lispFeaturesRouterTimeStamp = _LispFeaturesRouterTimeStamp_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 1, 1, 15),
    _LispFeaturesRouterTimeStamp_Type()
)
lispFeaturesRouterTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispFeaturesRouterTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    lispFeaturesRouterTimeStamp.setDescription("The value of sysUpTime at which the LISP feature was enabled on this device. If this information was present at the most recent reinitialization of the local management subsystem, then this object contains a zero value.")
_LispIidToVrfTable_Object = MibTable
lispIidToVrfTable = _LispIidToVrfTable_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 2)
)
if mibBuilder.loadTexts:
    lispIidToVrfTable.setStatus("current")
if mibBuilder.loadTexts:
    lispIidToVrfTable.setReference("RFC 6830, Section 5.5., and RFC 4382, Section 7.")
if mibBuilder.loadTexts:
    lispIidToVrfTable.setDescription("This table represents the mapping of a LISP Instance ID to a VRF.")
_LispIidToVrfEntry_Object = MibTableRow
lispIidToVrfEntry = _LispIidToVrfEntry_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 2, 1)
)
lispIidToVrfEntry.setIndexNames(
    (0, "LISP-MIB", "lispFeaturesInstanceID"),
)
if mibBuilder.loadTexts:
    lispIidToVrfEntry.setStatus("current")
if mibBuilder.loadTexts:
    lispIidToVrfEntry.setDescription("An entry (conceptual row) in the lispIidToVrfTable.")
_LispIidToVrfName_Type = MplsL3VpnName
_LispIidToVrfName_Object = MibTableColumn
lispIidToVrfName = _LispIidToVrfName_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 2, 1, 1),
    _LispIidToVrfName_Type()
)
lispIidToVrfName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispIidToVrfName.setStatus("current")
if mibBuilder.loadTexts:
    lispIidToVrfName.setDescription("The identifier for each VPN that is mapped to the given LISP Instance ID.")
_LispGlobalStatsTable_Object = MibTable
lispGlobalStatsTable = _LispGlobalStatsTable_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 3)
)
if mibBuilder.loadTexts:
    lispGlobalStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    lispGlobalStatsTable.setReference("RFC 6830, Section 6.1.")
if mibBuilder.loadTexts:
    lispGlobalStatsTable.setDescription("This table provides global statistics for a given Instance ID per address family on a LISP device.")
_LispGlobalStatsEntry_Object = MibTableRow
lispGlobalStatsEntry = _LispGlobalStatsEntry_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 3, 1)
)
lispGlobalStatsEntry.setIndexNames(
    (0, "LISP-MIB", "lispFeaturesInstanceID"),
    (0, "LISP-MIB", "lispFeaturesAddressFamily"),
)
if mibBuilder.loadTexts:
    lispGlobalStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    lispGlobalStatsEntry.setDescription("An entry (conceptual row) in the lispGlobalStatsTable.")
_LispGlobalStatsMapRequestsIn_Type = Counter64
_LispGlobalStatsMapRequestsIn_Object = MibTableColumn
lispGlobalStatsMapRequestsIn = _LispGlobalStatsMapRequestsIn_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 3, 1, 1),
    _LispGlobalStatsMapRequestsIn_Type()
)
lispGlobalStatsMapRequestsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispGlobalStatsMapRequestsIn.setStatus("current")
if mibBuilder.loadTexts:
    lispGlobalStatsMapRequestsIn.setDescription("Total number of map requests received by this device for any EID-Prefix of the given address family and Instance ID. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of LISP features being removed, which can be detected by observing the value of lispFeaturesRouterTimeStamp.")
_LispGlobalStatsMapRequestsOut_Type = Counter64
_LispGlobalStatsMapRequestsOut_Object = MibTableColumn
lispGlobalStatsMapRequestsOut = _LispGlobalStatsMapRequestsOut_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 3, 1, 2),
    _LispGlobalStatsMapRequestsOut_Type()
)
lispGlobalStatsMapRequestsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispGlobalStatsMapRequestsOut.setStatus("current")
if mibBuilder.loadTexts:
    lispGlobalStatsMapRequestsOut.setDescription("Total number of map requests sent by this device for any EID-Prefix of the given address family and Instance ID. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of LISP features being removed, which can be detected by observing the value of lispFeaturesRouterTimeStamp.")
_LispGlobalStatsMapRepliesIn_Type = Counter64
_LispGlobalStatsMapRepliesIn_Object = MibTableColumn
lispGlobalStatsMapRepliesIn = _LispGlobalStatsMapRepliesIn_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 3, 1, 3),
    _LispGlobalStatsMapRepliesIn_Type()
)
lispGlobalStatsMapRepliesIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispGlobalStatsMapRepliesIn.setStatus("current")
if mibBuilder.loadTexts:
    lispGlobalStatsMapRepliesIn.setDescription("Total number of map replies received by this device for any EID-Prefix of the given address family and Instance ID. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of LISP features being removed, which can be detected by observing the value of lispFeaturesRouterTimeStamp.")
_LispGlobalStatsMapRepliesOut_Type = Counter64
_LispGlobalStatsMapRepliesOut_Object = MibTableColumn
lispGlobalStatsMapRepliesOut = _LispGlobalStatsMapRepliesOut_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 3, 1, 4),
    _LispGlobalStatsMapRepliesOut_Type()
)
lispGlobalStatsMapRepliesOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispGlobalStatsMapRepliesOut.setStatus("current")
if mibBuilder.loadTexts:
    lispGlobalStatsMapRepliesOut.setDescription("Total number of map replies sent by this device for any EID prefix of the given address family and Instance ID. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of LISP features being removed, which can be detected by observing the value of lispFeaturesRouterTimeStamp.")
_LispGlobalStatsMapRegistersIn_Type = Counter64
_LispGlobalStatsMapRegistersIn_Object = MibTableColumn
lispGlobalStatsMapRegistersIn = _LispGlobalStatsMapRegistersIn_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 3, 1, 5),
    _LispGlobalStatsMapRegistersIn_Type()
)
lispGlobalStatsMapRegistersIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispGlobalStatsMapRegistersIn.setStatus("current")
if mibBuilder.loadTexts:
    lispGlobalStatsMapRegistersIn.setDescription("Total number of map registers received by this device for any EID-Prefix of the given address family and Instance ID. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of LISP features being removed, which can be detected by observing the value of lispFeaturesRouterTimeStamp.")
_LispGlobalStatsMapRegistersOut_Type = Counter64
_LispGlobalStatsMapRegistersOut_Object = MibTableColumn
lispGlobalStatsMapRegistersOut = _LispGlobalStatsMapRegistersOut_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 3, 1, 6),
    _LispGlobalStatsMapRegistersOut_Type()
)
lispGlobalStatsMapRegistersOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispGlobalStatsMapRegistersOut.setStatus("current")
if mibBuilder.loadTexts:
    lispGlobalStatsMapRegistersOut.setDescription("Total number of map registers sent by this device for any EID-Prefix of the given address family and Instance ID. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of LISP features being removed, which can be detected by observing the value of lispFeaturesRouterTimeStamp.")
_LispMappingDatabaseTable_Object = MibTable
lispMappingDatabaseTable = _LispMappingDatabaseTable_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 4)
)
if mibBuilder.loadTexts:
    lispMappingDatabaseTable.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseTable.setReference("RFC 6830, Section 6.")
if mibBuilder.loadTexts:
    lispMappingDatabaseTable.setDescription("This table represents the EID-to-RLOC mapping database that contains the EID-Prefix to RLOC mappings configured on an ETR. This table represents all such mappings for the given LISP site to which this device belongs.")
_LispMappingDatabaseEntry_Object = MibTableRow
lispMappingDatabaseEntry = _LispMappingDatabaseEntry_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 4, 1)
)
lispMappingDatabaseEntry.setIndexNames(
    (0, "LISP-MIB", "lispMappingDatabaseEidLength"),
    (0, "LISP-MIB", "lispMappingDatabaseEid"),
)
if mibBuilder.loadTexts:
    lispMappingDatabaseEntry.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseEntry.setDescription("An entry (conceptual row) in lispMappingDatabaseTable.")


class _LispMappingDatabaseEidLength_Type(Integer32):
    """Custom type lispMappingDatabaseEidLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 39),
    )


_LispMappingDatabaseEidLength_Type.__name__ = "Integer32"
_LispMappingDatabaseEidLength_Object = MibTableColumn
lispMappingDatabaseEidLength = _LispMappingDatabaseEidLength_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 4, 1, 1),
    _LispMappingDatabaseEidLength_Type()
)
lispMappingDatabaseEidLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispMappingDatabaseEidLength.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseEidLength.setDescription("This object gives the octet-length of lispMappingDatabaseEid.")
_LispMappingDatabaseEid_Type = LispAddressType
_LispMappingDatabaseEid_Object = MibTableColumn
lispMappingDatabaseEid = _LispMappingDatabaseEid_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 4, 1, 2),
    _LispMappingDatabaseEid_Type()
)
lispMappingDatabaseEid.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispMappingDatabaseEid.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseEid.setDescription("The EID-Prefix of the mapping database.")


class _LispMappingDatabaseLsb_Type(Unsigned32):
    """Custom type lispMappingDatabaseLsb based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_LispMappingDatabaseLsb_Type.__name__ = "Unsigned32"
_LispMappingDatabaseLsb_Object = MibTableColumn
lispMappingDatabaseLsb = _LispMappingDatabaseLsb_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 4, 1, 3),
    _LispMappingDatabaseLsb_Type()
)
lispMappingDatabaseLsb.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMappingDatabaseLsb.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseLsb.setDescription("The locator status bits for this EID-Prefix.")
_LispMappingDatabaseEidPartitioned_Type = TruthValue
_LispMappingDatabaseEidPartitioned_Object = MibTableColumn
lispMappingDatabaseEidPartitioned = _LispMappingDatabaseEidPartitioned_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 4, 1, 4),
    _LispMappingDatabaseEidPartitioned_Type()
)
lispMappingDatabaseEidPartitioned.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMappingDatabaseEidPartitioned.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseEidPartitioned.setDescription("Indicates if this device is partitioned from the site that contains this EID-Prefix. If this object is true, then it means this device is partitioned from the site.")


class _LispMappingDatabaseTimeStamp_Type(TimeStamp):
    """Custom type lispMappingDatabaseTimeStamp based on TimeStamp"""
    defaultValue = 0


_LispMappingDatabaseTimeStamp_Type.__name__ = "TimeStamp"
_LispMappingDatabaseTimeStamp_Object = MibTableColumn
lispMappingDatabaseTimeStamp = _LispMappingDatabaseTimeStamp_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 4, 1, 5),
    _LispMappingDatabaseTimeStamp_Type()
)
lispMappingDatabaseTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMappingDatabaseTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseTimeStamp.setDescription("The value of sysUpTime at which the EID Prefix information represented by this mapping database entry was configured on this device. If this information was present at the most recent reinitialization of the local management subsystem, then this object contains a zero value.")
_LispMappingDatabaseDecapOctets_Type = Counter64
_LispMappingDatabaseDecapOctets_Object = MibTableColumn
lispMappingDatabaseDecapOctets = _LispMappingDatabaseDecapOctets_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 4, 1, 6),
    _LispMappingDatabaseDecapOctets_Type()
)
lispMappingDatabaseDecapOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMappingDatabaseDecapOctets.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseDecapOctets.setDescription("The number of octets, after decapsulation, of LISP packets that were decapsulated by this device addressed to a host within this EID-Prefix. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of LISP features being removed, which can be detected by observing the value of lispMappingDatabaseTimeStamp.")
_LispMappingDatabaseDecapPackets_Type = Counter64
_LispMappingDatabaseDecapPackets_Object = MibTableColumn
lispMappingDatabaseDecapPackets = _LispMappingDatabaseDecapPackets_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 4, 1, 7),
    _LispMappingDatabaseDecapPackets_Type()
)
lispMappingDatabaseDecapPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMappingDatabaseDecapPackets.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseDecapPackets.setDescription("The number of LISP packets that were decapsulated by this device addressed to a host within this EID-Prefix. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of LISP features being removed, which can be detected by observing the value of lispMappingDatabaseTimeStamp.")
_LispMappingDatabaseEncapOctets_Type = Counter64
_LispMappingDatabaseEncapOctets_Object = MibTableColumn
lispMappingDatabaseEncapOctets = _LispMappingDatabaseEncapOctets_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 4, 1, 8),
    _LispMappingDatabaseEncapOctets_Type()
)
lispMappingDatabaseEncapOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMappingDatabaseEncapOctets.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseEncapOctets.setDescription("The number of octets, before encapsulation, of LISP packets that were encapsulated by this device, whose inner header source address matched this EID-Prefix. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of LISP features being removed, which can be detected by observing the value of lispMappingDatabaseTimeStamp.")
_LispMappingDatabaseEncapPackets_Type = Counter64
_LispMappingDatabaseEncapPackets_Object = MibTableColumn
lispMappingDatabaseEncapPackets = _LispMappingDatabaseEncapPackets_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 4, 1, 9),
    _LispMappingDatabaseEncapPackets_Type()
)
lispMappingDatabaseEncapPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMappingDatabaseEncapPackets.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseEncapPackets.setDescription("The number of LISP packets that were encapsulated by this device whose inner header source address matched this EID prefix. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of LISP features being removed, which can be detected by observing the value of lispMappingDatabaseTimeStamp.")
_LispMappingDatabaseLocatorTable_Object = MibTable
lispMappingDatabaseLocatorTable = _LispMappingDatabaseLocatorTable_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 5)
)
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorTable.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorTable.setReference("RFC 6830, Section 6.2.")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorTable.setDescription("This table represents the set of routing locators per EID prefix contained in the EID-to-RLOC database configured on this ETR.")
_LispMappingDatabaseLocatorEntry_Object = MibTableRow
lispMappingDatabaseLocatorEntry = _LispMappingDatabaseLocatorEntry_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 5, 1)
)
lispMappingDatabaseLocatorEntry.setIndexNames(
    (0, "LISP-MIB", "lispMappingDatabaseEidLength"),
    (0, "LISP-MIB", "lispMappingDatabaseEid"),
    (0, "LISP-MIB", "lispMappingDatabaseLocatorRlocLength"),
    (0, "LISP-MIB", "lispMappingDatabaseLocatorRloc"),
)
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorEntry.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorEntry.setDescription("An entry (conceptual row) in the lispMappingDatabaseLocatorTable.")


class _LispMappingDatabaseLocatorRlocLength_Type(Integer32):
    """Custom type lispMappingDatabaseLocatorRlocLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 39),
    )


_LispMappingDatabaseLocatorRlocLength_Type.__name__ = "Integer32"
_LispMappingDatabaseLocatorRlocLength_Object = MibTableColumn
lispMappingDatabaseLocatorRlocLength = _LispMappingDatabaseLocatorRlocLength_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 5, 1, 1),
    _LispMappingDatabaseLocatorRlocLength_Type()
)
lispMappingDatabaseLocatorRlocLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocLength.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocLength.setDescription("This object is used to get the octet-length of lispMappingDatabaseLocatorRloc.")
_LispMappingDatabaseLocatorRloc_Type = LispAddressType
_LispMappingDatabaseLocatorRloc_Object = MibTableColumn
lispMappingDatabaseLocatorRloc = _LispMappingDatabaseLocatorRloc_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 5, 1, 2),
    _LispMappingDatabaseLocatorRloc_Type()
)
lispMappingDatabaseLocatorRloc.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRloc.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRloc.setDescription("This object is a locator for the given EID-Prefix in the mapping database.")


class _LispMappingDatabaseLocatorRlocPriority_Type(Integer32):
    """Custom type lispMappingDatabaseLocatorRlocPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_LispMappingDatabaseLocatorRlocPriority_Type.__name__ = "Integer32"
_LispMappingDatabaseLocatorRlocPriority_Object = MibTableColumn
lispMappingDatabaseLocatorRlocPriority = _LispMappingDatabaseLocatorRlocPriority_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 5, 1, 3),
    _LispMappingDatabaseLocatorRlocPriority_Type()
)
lispMappingDatabaseLocatorRlocPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocPriority.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocPriority.setDescription("The unicast priority of the RLOC.")


class _LispMappingDatabaseLocatorRlocWeight_Type(Integer32):
    """Custom type lispMappingDatabaseLocatorRlocWeight based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_LispMappingDatabaseLocatorRlocWeight_Type.__name__ = "Integer32"
_LispMappingDatabaseLocatorRlocWeight_Object = MibTableColumn
lispMappingDatabaseLocatorRlocWeight = _LispMappingDatabaseLocatorRlocWeight_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 5, 1, 4),
    _LispMappingDatabaseLocatorRlocWeight_Type()
)
lispMappingDatabaseLocatorRlocWeight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocWeight.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocWeight.setDescription("The unicast weight of the RLOC.")


class _LispMappingDatabaseLocatorRlocMPriority_Type(Integer32):
    """Custom type lispMappingDatabaseLocatorRlocMPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_LispMappingDatabaseLocatorRlocMPriority_Type.__name__ = "Integer32"
_LispMappingDatabaseLocatorRlocMPriority_Object = MibTableColumn
lispMappingDatabaseLocatorRlocMPriority = _LispMappingDatabaseLocatorRlocMPriority_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 5, 1, 5),
    _LispMappingDatabaseLocatorRlocMPriority_Type()
)
lispMappingDatabaseLocatorRlocMPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocMPriority.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocMPriority.setDescription("The multicast priority of the RLOC.")


class _LispMappingDatabaseLocatorRlocMWeight_Type(Integer32):
    """Custom type lispMappingDatabaseLocatorRlocMWeight based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_LispMappingDatabaseLocatorRlocMWeight_Type.__name__ = "Integer32"
_LispMappingDatabaseLocatorRlocMWeight_Object = MibTableColumn
lispMappingDatabaseLocatorRlocMWeight = _LispMappingDatabaseLocatorRlocMWeight_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 5, 1, 6),
    _LispMappingDatabaseLocatorRlocMWeight_Type()
)
lispMappingDatabaseLocatorRlocMWeight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocMWeight.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocMWeight.setDescription("The multicast weight of the RLOC.")


class _LispMappingDatabaseLocatorRlocState_Type(Integer32):
    """Custom type lispMappingDatabaseLocatorRlocState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("unreachable", 3))
    )


_LispMappingDatabaseLocatorRlocState_Type.__name__ = "Integer32"
_LispMappingDatabaseLocatorRlocState_Object = MibTableColumn
lispMappingDatabaseLocatorRlocState = _LispMappingDatabaseLocatorRlocState_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 5, 1, 7),
    _LispMappingDatabaseLocatorRlocState_Type()
)
lispMappingDatabaseLocatorRlocState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocState.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocState.setDescription("The state of this RLOC as per this device. (1 = RLOC is up; 2 = RLOC is down; 3 = RLOC is unreachable).")


class _LispMappingDatabaseLocatorRlocLocal_Type(Integer32):
    """Custom type lispMappingDatabaseLocatorRlocLocal based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("siteself", 1),
          ("sitelocal", 2))
    )


_LispMappingDatabaseLocatorRlocLocal_Type.__name__ = "Integer32"
_LispMappingDatabaseLocatorRlocLocal_Object = MibTableColumn
lispMappingDatabaseLocatorRlocLocal = _LispMappingDatabaseLocatorRlocLocal_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 5, 1, 8),
    _LispMappingDatabaseLocatorRlocLocal_Type()
)
lispMappingDatabaseLocatorRlocLocal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocLocal.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocLocal.setDescription("Indicates whether the RLOC is local to this device (or remote, meaning local to another device in the same LISP site). (1 = RLOC is an address on this device; 2 = RLOC is an address on another device).")


class _LispMappingDatabaseLocatorRlocTimeStamp_Type(TimeStamp):
    """Custom type lispMappingDatabaseLocatorRlocTimeStamp based on TimeStamp"""
    defaultValue = 0


_LispMappingDatabaseLocatorRlocTimeStamp_Type.__name__ = "TimeStamp"
_LispMappingDatabaseLocatorRlocTimeStamp_Object = MibTableColumn
lispMappingDatabaseLocatorRlocTimeStamp = _LispMappingDatabaseLocatorRlocTimeStamp_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 5, 1, 9),
    _LispMappingDatabaseLocatorRlocTimeStamp_Type()
)
lispMappingDatabaseLocatorRlocTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocTimeStamp.setDescription("The value of sysUpTime at which the RLOC of the EID Prefix represented by this mapping database entry was configured on this device. If this information was present at the most recent reinitialization of the local management subsystem, then this object contains a zero value.")
_LispMappingDatabaseLocatorRlocDecapOctets_Type = Counter64
_LispMappingDatabaseLocatorRlocDecapOctets_Object = MibTableColumn
lispMappingDatabaseLocatorRlocDecapOctets = _LispMappingDatabaseLocatorRlocDecapOctets_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 5, 1, 10),
    _LispMappingDatabaseLocatorRlocDecapOctets_Type()
)
lispMappingDatabaseLocatorRlocDecapOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocDecapOctets.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocDecapOctets.setDescription("The number of octets of LISP packets that were addressed to this RLOC of the EID-Prefix and were decapsulated. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of database mappings getting reconfigured or RLOC status changes, which can be detected by observing the value of lispMappingDatabaseLocatorRlocTimeStamp.")
_LispMappingDatabaseLocatorRlocDecapPackets_Type = Counter64
_LispMappingDatabaseLocatorRlocDecapPackets_Object = MibTableColumn
lispMappingDatabaseLocatorRlocDecapPackets = _LispMappingDatabaseLocatorRlocDecapPackets_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 5, 1, 11),
    _LispMappingDatabaseLocatorRlocDecapPackets_Type()
)
lispMappingDatabaseLocatorRlocDecapPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocDecapPackets.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocDecapPackets.setDescription("The number of LISP packets that were addressed to this RLOC of the EID-Prefix and were decapsulated. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of database mappings getting reconfigured or RLOC status changes, which can be detected by observing the value of lispMappingDatabaseLocatorRlocTimeStamp.")
_LispMappingDatabaseLocatorRlocEncapOctets_Type = Counter64
_LispMappingDatabaseLocatorRlocEncapOctets_Object = MibTableColumn
lispMappingDatabaseLocatorRlocEncapOctets = _LispMappingDatabaseLocatorRlocEncapOctets_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 5, 1, 12),
    _LispMappingDatabaseLocatorRlocEncapOctets_Type()
)
lispMappingDatabaseLocatorRlocEncapOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocEncapOctets.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocEncapOctets.setDescription("The number of octets of LISP packets that were encapsulated by this device using this RLOC address as the source, and that were sourced by an address of this EID-Prefix. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of database mappings getting reconfigured or RLOC status changes, which can be detected by observing the value of lispMappingDatabaseLocatorRlocTimeStamp.")
_LispMappingDatabaseLocatorRlocEncapPackets_Type = Counter64
_LispMappingDatabaseLocatorRlocEncapPackets_Object = MibTableColumn
lispMappingDatabaseLocatorRlocEncapPackets = _LispMappingDatabaseLocatorRlocEncapPackets_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 5, 1, 13),
    _LispMappingDatabaseLocatorRlocEncapPackets_Type()
)
lispMappingDatabaseLocatorRlocEncapPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocEncapPackets.setStatus("current")
if mibBuilder.loadTexts:
    lispMappingDatabaseLocatorRlocEncapPackets.setDescription("The number of LISP packets that were encapsulated by this device using this RLOC address as the source and that were sourced by an address of this EID-Prefix. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of database mappings getting reconfigured or RLOC status changes, which can be detected by observing the value of lispMappingDatabaseLocatorRlocTimeStamp.")
_LispMapCacheTable_Object = MibTable
lispMapCacheTable = _LispMapCacheTable_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 6)
)
if mibBuilder.loadTexts:
    lispMapCacheTable.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheTable.setReference("RFC 6830, Sections 6 and Section 12.")
if mibBuilder.loadTexts:
    lispMapCacheTable.setDescription("This table represents the short-lived, on-demand table on an ITR that stores, tracks, and is responsible for timing-out and otherwise validating EID-to-RLOC mappings.")
_LispMapCacheEntry_Object = MibTableRow
lispMapCacheEntry = _LispMapCacheEntry_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 6, 1)
)
lispMapCacheEntry.setIndexNames(
    (0, "LISP-MIB", "lispMapCacheEidLength"),
    (0, "LISP-MIB", "lispMapCacheEid"),
)
if mibBuilder.loadTexts:
    lispMapCacheEntry.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheEntry.setDescription("An entry (conceptual row) in the lispMapCacheTable.")


class _LispMapCacheEidLength_Type(Integer32):
    """Custom type lispMapCacheEidLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 39),
    )


_LispMapCacheEidLength_Type.__name__ = "Integer32"
_LispMapCacheEidLength_Object = MibTableColumn
lispMapCacheEidLength = _LispMapCacheEidLength_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 6, 1, 1),
    _LispMapCacheEidLength_Type()
)
lispMapCacheEidLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispMapCacheEidLength.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheEidLength.setDescription("This object is used to get the octet-length of lispMapCacheEid.")
_LispMapCacheEid_Type = LispAddressType
_LispMapCacheEid_Object = MibTableColumn
lispMapCacheEid = _LispMapCacheEid_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 6, 1, 2),
    _LispMapCacheEid_Type()
)
lispMapCacheEid.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispMapCacheEid.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheEid.setDescription("The EID-Prefix in the mapping cache.")


class _LispMapCacheEidTimeStamp_Type(TimeStamp):
    """Custom type lispMapCacheEidTimeStamp based on TimeStamp"""
    defaultValue = 0


_LispMapCacheEidTimeStamp_Type.__name__ = "TimeStamp"
_LispMapCacheEidTimeStamp_Object = MibTableColumn
lispMapCacheEidTimeStamp = _LispMapCacheEidTimeStamp_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 6, 1, 3),
    _LispMapCacheEidTimeStamp_Type()
)
lispMapCacheEidTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheEidTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheEidTimeStamp.setDescription("The value of sysUpTime at which the EID Prefix information represented by this entry was learned by this device. If this information was present at the most recent reinitialization of the local management subsystem, then this object contains a zero value.")
_LispMapCacheEidExpiryTime_Type = TimeTicks
_LispMapCacheEidExpiryTime_Object = MibTableColumn
lispMapCacheEidExpiryTime = _LispMapCacheEidExpiryTime_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 6, 1, 4),
    _LispMapCacheEidExpiryTime_Type()
)
lispMapCacheEidExpiryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheEidExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheEidExpiryTime.setDescription("The time remaining before the ITR times-out this EID-Prefix.")
_LispMapCacheEidState_Type = TruthValue
_LispMapCacheEidState_Object = MibTableColumn
lispMapCacheEidState = _LispMapCacheEidState_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 6, 1, 5),
    _LispMapCacheEidState_Type()
)
lispMapCacheEidState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheEidState.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheEidState.setDescription("This object is used to indicate the activity of this EID prefix. If this object is true, then it means this EID prefix is seeing activity.")
_LispMapCacheEidAuthoritative_Type = TruthValue
_LispMapCacheEidAuthoritative_Object = MibTableColumn
lispMapCacheEidAuthoritative = _LispMapCacheEidAuthoritative_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 6, 1, 6),
    _LispMapCacheEidAuthoritative_Type()
)
lispMapCacheEidAuthoritative.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheEidAuthoritative.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheEidAuthoritative.setDescription("This object is used to indicate whether the EID-Prefix was installed by an authoritative map-reply. If this object is true, then it means this EID-Prefix was installed by an authoritative map-reply.")
_LispMapCacheEidDecapOctets_Type = Counter64
_LispMapCacheEidDecapOctets_Object = MibTableColumn
lispMapCacheEidDecapOctets = _LispMapCacheEidDecapOctets_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 6, 1, 7),
    _LispMapCacheEidDecapOctets_Type()
)
lispMapCacheEidDecapOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheEidDecapOctets.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheEidDecapOctets.setDescription("The number of octets of LISP packets that were decapsulated by this device and were sourced from a remote host within this EID-Prefix. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of cache being removed and replaced, which can be detected by observing the value of lispMapCacheEidTimeStamp.")
_LispMapCacheEidDecapPackets_Type = Counter64
_LispMapCacheEidDecapPackets_Object = MibTableColumn
lispMapCacheEidDecapPackets = _LispMapCacheEidDecapPackets_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 6, 1, 8),
    _LispMapCacheEidDecapPackets_Type()
)
lispMapCacheEidDecapPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheEidDecapPackets.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheEidDecapPackets.setDescription("The number of LISP packets that were decapsulated by this device and were sourced from a remote host within this EID-Prefix. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of cache being removed and replaced, which can be detected by observing the value of lispMapCacheEidTimeStamp.")
_LispMapCacheEidEncapOctets_Type = Counter64
_LispMapCacheEidEncapOctets_Object = MibTableColumn
lispMapCacheEidEncapOctets = _LispMapCacheEidEncapOctets_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 6, 1, 9),
    _LispMapCacheEidEncapOctets_Type()
)
lispMapCacheEidEncapOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheEidEncapOctets.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheEidEncapOctets.setDescription("The number of octets of LISP packets that were encapsulated by this device using the given EID-Prefix in the map-cache. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of cache being removed and replaced, which can be detected by observing the value of lispMapCacheEidTimeStamp.")
_LispMapCacheEidEncapPackets_Type = Counter64
_LispMapCacheEidEncapPackets_Object = MibTableColumn
lispMapCacheEidEncapPackets = _LispMapCacheEidEncapPackets_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 6, 1, 10),
    _LispMapCacheEidEncapPackets_Type()
)
lispMapCacheEidEncapPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheEidEncapPackets.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheEidEncapPackets.setDescription("The number of LISP packets that were encapsulated by this device using the given EID-Prefix in the map-cache. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of cache being removed and replaced, which can be detected by observing the value of lispMapCacheEidTimeStamp.")
_LispMapCacheLocatorTable_Object = MibTable
lispMapCacheLocatorTable = _LispMapCacheLocatorTable_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 7)
)
if mibBuilder.loadTexts:
    lispMapCacheLocatorTable.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheLocatorTable.setReference("RFC 6830, Section 6.3.")
if mibBuilder.loadTexts:
    lispMapCacheLocatorTable.setDescription("This table represents the set of locators per EID-Prefix contained in the map-cache table of an ITR.")
_LispMapCacheLocatorEntry_Object = MibTableRow
lispMapCacheLocatorEntry = _LispMapCacheLocatorEntry_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 7, 1)
)
lispMapCacheLocatorEntry.setIndexNames(
    (0, "LISP-MIB", "lispMapCacheEidLength"),
    (0, "LISP-MIB", "lispMapCacheEid"),
    (0, "LISP-MIB", "lispMapCacheLocatorRlocLength"),
    (0, "LISP-MIB", "lispMapCacheLocatorRloc"),
)
if mibBuilder.loadTexts:
    lispMapCacheLocatorEntry.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheLocatorEntry.setDescription("An entry (conceptual row) in the lispMapCacheLocatorTable.")


class _LispMapCacheLocatorRlocLength_Type(Integer32):
    """Custom type lispMapCacheLocatorRlocLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 39),
    )


_LispMapCacheLocatorRlocLength_Type.__name__ = "Integer32"
_LispMapCacheLocatorRlocLength_Object = MibTableColumn
lispMapCacheLocatorRlocLength = _LispMapCacheLocatorRlocLength_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 7, 1, 1),
    _LispMapCacheLocatorRlocLength_Type()
)
lispMapCacheLocatorRlocLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocLength.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocLength.setDescription("This object is used to get the octet-length of lispMapCacheLocatorRloc.")
_LispMapCacheLocatorRloc_Type = LispAddressType
_LispMapCacheLocatorRloc_Object = MibTableColumn
lispMapCacheLocatorRloc = _LispMapCacheLocatorRloc_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 7, 1, 2),
    _LispMapCacheLocatorRloc_Type()
)
lispMapCacheLocatorRloc.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRloc.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRloc.setDescription("The locator for the EID-Prefix in the mapping cache.")


class _LispMapCacheLocatorRlocPriority_Type(Integer32):
    """Custom type lispMapCacheLocatorRlocPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_LispMapCacheLocatorRlocPriority_Type.__name__ = "Integer32"
_LispMapCacheLocatorRlocPriority_Object = MibTableColumn
lispMapCacheLocatorRlocPriority = _LispMapCacheLocatorRlocPriority_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 7, 1, 3),
    _LispMapCacheLocatorRlocPriority_Type()
)
lispMapCacheLocatorRlocPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocPriority.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocPriority.setDescription("The unicast priority of the RLOC for this EID-Prefix (0-255); lower is more preferred.")


class _LispMapCacheLocatorRlocWeight_Type(Integer32):
    """Custom type lispMapCacheLocatorRlocWeight based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_LispMapCacheLocatorRlocWeight_Type.__name__ = "Integer32"
_LispMapCacheLocatorRlocWeight_Object = MibTableColumn
lispMapCacheLocatorRlocWeight = _LispMapCacheLocatorRlocWeight_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 7, 1, 4),
    _LispMapCacheLocatorRlocWeight_Type()
)
lispMapCacheLocatorRlocWeight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocWeight.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocWeight.setDescription("The unicast weight of the RLOC for this EID-Prefix (0 - 100) percentage.")


class _LispMapCacheLocatorRlocMPriority_Type(Integer32):
    """Custom type lispMapCacheLocatorRlocMPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_LispMapCacheLocatorRlocMPriority_Type.__name__ = "Integer32"
_LispMapCacheLocatorRlocMPriority_Object = MibTableColumn
lispMapCacheLocatorRlocMPriority = _LispMapCacheLocatorRlocMPriority_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 7, 1, 5),
    _LispMapCacheLocatorRlocMPriority_Type()
)
lispMapCacheLocatorRlocMPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocMPriority.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocMPriority.setDescription("The multicast priority of the RLOC for this EID-Prefix (0-255); lower is more preferred.")


class _LispMapCacheLocatorRlocMWeight_Type(Integer32):
    """Custom type lispMapCacheLocatorRlocMWeight based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_LispMapCacheLocatorRlocMWeight_Type.__name__ = "Integer32"
_LispMapCacheLocatorRlocMWeight_Object = MibTableColumn
lispMapCacheLocatorRlocMWeight = _LispMapCacheLocatorRlocMWeight_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 7, 1, 6),
    _LispMapCacheLocatorRlocMWeight_Type()
)
lispMapCacheLocatorRlocMWeight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocMWeight.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocMWeight.setDescription("The multicast weight of the RLOC for this EID-Prefix (0 - 100) percentage.")


class _LispMapCacheLocatorRlocState_Type(Integer32):
    """Custom type lispMapCacheLocatorRlocState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("unreachable", 3))
    )


_LispMapCacheLocatorRlocState_Type.__name__ = "Integer32"
_LispMapCacheLocatorRlocState_Object = MibTableColumn
lispMapCacheLocatorRlocState = _LispMapCacheLocatorRlocState_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 7, 1, 7),
    _LispMapCacheLocatorRlocState_Type()
)
lispMapCacheLocatorRlocState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocState.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocState.setDescription("The state of this RLOC as per this device (1 = RLOC is up; 2 = RLOC is down; 3 = RLOC is unreachable).")


class _LispMapCacheLocatorRlocTimeStamp_Type(TimeStamp):
    """Custom type lispMapCacheLocatorRlocTimeStamp based on TimeStamp"""
    defaultValue = 0


_LispMapCacheLocatorRlocTimeStamp_Type.__name__ = "TimeStamp"
_LispMapCacheLocatorRlocTimeStamp_Object = MibTableColumn
lispMapCacheLocatorRlocTimeStamp = _LispMapCacheLocatorRlocTimeStamp_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 7, 1, 8),
    _LispMapCacheLocatorRlocTimeStamp_Type()
)
lispMapCacheLocatorRlocTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocTimeStamp.setDescription("The value of sysUpTime at which the RLOC of EID-Prefix information represented by this entry was learned by this device. If this information was present at the most recent reinitialization of the local management subsystem, then this object contains a zero value.")
_LispMapCacheLocatorRlocLastPriorityChange_Type = TimeTicks
_LispMapCacheLocatorRlocLastPriorityChange_Object = MibTableColumn
lispMapCacheLocatorRlocLastPriorityChange = _LispMapCacheLocatorRlocLastPriorityChange_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 7, 1, 9),
    _LispMapCacheLocatorRlocLastPriorityChange_Type()
)
lispMapCacheLocatorRlocLastPriorityChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocLastPriorityChange.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocLastPriorityChange.setDescription("Time elapsed since the last change of the unicast priority of the RLOC for this EID-Prefix. Note that this is independent of lispMapCacheLocatorRlocTimeStamp.")
_LispMapCacheLocatorRlocLastWeightChange_Type = TimeTicks
_LispMapCacheLocatorRlocLastWeightChange_Object = MibTableColumn
lispMapCacheLocatorRlocLastWeightChange = _LispMapCacheLocatorRlocLastWeightChange_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 7, 1, 10),
    _LispMapCacheLocatorRlocLastWeightChange_Type()
)
lispMapCacheLocatorRlocLastWeightChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocLastWeightChange.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocLastWeightChange.setDescription("Time elapsed since the last change of the unicast weight of the RLOC for this EID-Prefix. Note that this is independent of lispMapCacheLocatorRlocTimeStamp.")
_LispMapCacheLocatorRlocLastMPriorityChange_Type = TimeTicks
_LispMapCacheLocatorRlocLastMPriorityChange_Object = MibTableColumn
lispMapCacheLocatorRlocLastMPriorityChange = _LispMapCacheLocatorRlocLastMPriorityChange_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 7, 1, 11),
    _LispMapCacheLocatorRlocLastMPriorityChange_Type()
)
lispMapCacheLocatorRlocLastMPriorityChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocLastMPriorityChange.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocLastMPriorityChange.setDescription("Time since the last change of the multicast priority of the RLOC for this EID-Prefix.")
_LispMapCacheLocatorRlocLastMWeightChange_Type = TimeTicks
_LispMapCacheLocatorRlocLastMWeightChange_Object = MibTableColumn
lispMapCacheLocatorRlocLastMWeightChange = _LispMapCacheLocatorRlocLastMWeightChange_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 7, 1, 12),
    _LispMapCacheLocatorRlocLastMWeightChange_Type()
)
lispMapCacheLocatorRlocLastMWeightChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocLastMWeightChange.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocLastMWeightChange.setDescription("Time since the last change of the multicast weight of the RLOC for this EID-Prefix.")
_LispMapCacheLocatorRlocLastStateChange_Type = TimeTicks
_LispMapCacheLocatorRlocLastStateChange_Object = MibTableColumn
lispMapCacheLocatorRlocLastStateChange = _LispMapCacheLocatorRlocLastStateChange_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 7, 1, 13),
    _LispMapCacheLocatorRlocLastStateChange_Type()
)
lispMapCacheLocatorRlocLastStateChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocLastStateChange.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocLastStateChange.setDescription("Time since the last change of the up/down state of the RLOC for this EID-Prefix.")
_LispMapCacheLocatorRlocRtt_Type = TimeTicks
_LispMapCacheLocatorRlocRtt_Object = MibTableColumn
lispMapCacheLocatorRlocRtt = _LispMapCacheLocatorRlocRtt_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 7, 1, 14),
    _LispMapCacheLocatorRlocRtt_Type()
)
lispMapCacheLocatorRlocRtt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocRtt.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocRtt.setDescription("Round-trip time of RLOC probe and map-reply for this RLOC address for this prefix.")
_LispMapCacheLocatorRlocDecapOctets_Type = Counter64
_LispMapCacheLocatorRlocDecapOctets_Object = MibTableColumn
lispMapCacheLocatorRlocDecapOctets = _LispMapCacheLocatorRlocDecapOctets_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 7, 1, 15),
    _LispMapCacheLocatorRlocDecapOctets_Type()
)
lispMapCacheLocatorRlocDecapOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocDecapOctets.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocDecapOctets.setDescription("The number of octets of LISP packets that were decapsulated by this device and were sourced from a remote host within this EID-Prefix and were encapsulated for this RLOC. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of RLOC of cache being removed and replaced, which can be detected by observing the value of lispMapCacheLocatorRlocTimeStamp.")
_LispMapCacheLocatorRlocDecapPackets_Type = Counter64
_LispMapCacheLocatorRlocDecapPackets_Object = MibTableColumn
lispMapCacheLocatorRlocDecapPackets = _LispMapCacheLocatorRlocDecapPackets_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 7, 1, 16),
    _LispMapCacheLocatorRlocDecapPackets_Type()
)
lispMapCacheLocatorRlocDecapPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocDecapPackets.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocDecapPackets.setDescription("The number of LISP packets that were decapsulated by this device and were sourced from a remote host within this EID-Prefix and were encapsulated for this RLOC. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of RLOC of cache being removed and replaced, which can be detected by observing the value of lispMapCacheLocatorRlocTimeStamp.")
_LispMapCacheLocatorRlocEncapOctets_Type = Counter64
_LispMapCacheLocatorRlocEncapOctets_Object = MibTableColumn
lispMapCacheLocatorRlocEncapOctets = _LispMapCacheLocatorRlocEncapOctets_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 7, 1, 17),
    _LispMapCacheLocatorRlocEncapOctets_Type()
)
lispMapCacheLocatorRlocEncapOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocEncapOctets.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocEncapOctets.setDescription("The number of octets of LISP packets that matched this EID-Prefix and were encapsulated using this RLOC address. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of RLOC of cache being removed and replaced, which can be detected by observing the value of lispMapCacheLocatorRlocTimeStamp.")
_LispMapCacheLocatorRlocEncapPackets_Type = Counter64
_LispMapCacheLocatorRlocEncapPackets_Object = MibTableColumn
lispMapCacheLocatorRlocEncapPackets = _LispMapCacheLocatorRlocEncapPackets_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 7, 1, 18),
    _LispMapCacheLocatorRlocEncapPackets_Type()
)
lispMapCacheLocatorRlocEncapPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocEncapPackets.setStatus("current")
if mibBuilder.loadTexts:
    lispMapCacheLocatorRlocEncapPackets.setDescription("The number of LISP packets that matched this EID-Prefix and were encapsulated using this RLOC address. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of RLOC of cache being removed and replaced, which can be detected by observing the value of lispMapCacheLocatorRlocTimeStamp.")
_LispConfiguredLocatorTable_Object = MibTable
lispConfiguredLocatorTable = _LispConfiguredLocatorTable_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 8)
)
if mibBuilder.loadTexts:
    lispConfiguredLocatorTable.setStatus("current")
if mibBuilder.loadTexts:
    lispConfiguredLocatorTable.setReference("RFC 6830, Section 6.3.")
if mibBuilder.loadTexts:
    lispConfiguredLocatorTable.setDescription("This table represents the set of routing locators configured on this device. Note that the addresses configured by Proxy-ITR are treated as routing locators and therefore can be part of this table.")
_LispConfiguredLocatorEntry_Object = MibTableRow
lispConfiguredLocatorEntry = _LispConfiguredLocatorEntry_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 8, 1)
)
lispConfiguredLocatorEntry.setIndexNames(
    (0, "LISP-MIB", "lispConfiguredLocatorRlocLength"),
    (0, "LISP-MIB", "lispConfiguredLocatorRloc"),
)
if mibBuilder.loadTexts:
    lispConfiguredLocatorEntry.setStatus("current")
if mibBuilder.loadTexts:
    lispConfiguredLocatorEntry.setDescription("An entry (conceptual row) in the lispConfiguredLocatorTable.")


class _LispConfiguredLocatorRlocLength_Type(Integer32):
    """Custom type lispConfiguredLocatorRlocLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 39),
    )


_LispConfiguredLocatorRlocLength_Type.__name__ = "Integer32"
_LispConfiguredLocatorRlocLength_Object = MibTableColumn
lispConfiguredLocatorRlocLength = _LispConfiguredLocatorRlocLength_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 8, 1, 1),
    _LispConfiguredLocatorRlocLength_Type()
)
lispConfiguredLocatorRlocLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispConfiguredLocatorRlocLength.setStatus("current")
if mibBuilder.loadTexts:
    lispConfiguredLocatorRlocLength.setDescription("This object is used to get the octet-length of lispConfiguredLocatorRloc.")
_LispConfiguredLocatorRloc_Type = LispAddressType
_LispConfiguredLocatorRloc_Object = MibTableColumn
lispConfiguredLocatorRloc = _LispConfiguredLocatorRloc_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 8, 1, 2),
    _LispConfiguredLocatorRloc_Type()
)
lispConfiguredLocatorRloc.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispConfiguredLocatorRloc.setStatus("current")
if mibBuilder.loadTexts:
    lispConfiguredLocatorRloc.setDescription("This object is an RLOC address configured on this device. It can be an RLOC that is local to this device or can be an RLOC that belongs to another ETR within the same site. Proxy-ITR address is treated as an RLOC.")


class _LispConfiguredLocatorRlocState_Type(Integer32):
    """Custom type lispConfiguredLocatorRlocState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("unreachable", 3))
    )


_LispConfiguredLocatorRlocState_Type.__name__ = "Integer32"
_LispConfiguredLocatorRlocState_Object = MibTableColumn
lispConfiguredLocatorRlocState = _LispConfiguredLocatorRlocState_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 8, 1, 3),
    _LispConfiguredLocatorRlocState_Type()
)
lispConfiguredLocatorRlocState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispConfiguredLocatorRlocState.setStatus("current")
if mibBuilder.loadTexts:
    lispConfiguredLocatorRlocState.setDescription("The state of this RLOC as per this device. (1 = RLOC is up; 2 = RLOC is down; 3 = RLOC is unreachable).")


class _LispConfiguredLocatorRlocLocal_Type(Integer32):
    """Custom type lispConfiguredLocatorRlocLocal based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("siteself", 1),
          ("sitelocal", 2))
    )


_LispConfiguredLocatorRlocLocal_Type.__name__ = "Integer32"
_LispConfiguredLocatorRlocLocal_Object = MibTableColumn
lispConfiguredLocatorRlocLocal = _LispConfiguredLocatorRlocLocal_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 8, 1, 4),
    _LispConfiguredLocatorRlocLocal_Type()
)
lispConfiguredLocatorRlocLocal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispConfiguredLocatorRlocLocal.setStatus("current")
if mibBuilder.loadTexts:
    lispConfiguredLocatorRlocLocal.setDescription("Indicates whether the RLOC is local to this device (or remote, meaning local to another device in the same LISP site). (1 = RLOC is an address on this device; 2 = RLOC is an address on another device).")


class _LispConfiguredLocatorRlocTimeStamp_Type(TimeStamp):
    """Custom type lispConfiguredLocatorRlocTimeStamp based on TimeStamp"""
    defaultValue = 0


_LispConfiguredLocatorRlocTimeStamp_Type.__name__ = "TimeStamp"
_LispConfiguredLocatorRlocTimeStamp_Object = MibTableColumn
lispConfiguredLocatorRlocTimeStamp = _LispConfiguredLocatorRlocTimeStamp_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 8, 1, 5),
    _LispConfiguredLocatorRlocTimeStamp_Type()
)
lispConfiguredLocatorRlocTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispConfiguredLocatorRlocTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    lispConfiguredLocatorRlocTimeStamp.setDescription("The value of sysUpTime at which the RLOC was configured on this device. If this information was present at the most recent reinitialization of the local management subsystem, then this object contains a zero value.")
_LispConfiguredLocatorRlocDecapOctets_Type = Counter64
_LispConfiguredLocatorRlocDecapOctets_Object = MibTableColumn
lispConfiguredLocatorRlocDecapOctets = _LispConfiguredLocatorRlocDecapOctets_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 8, 1, 6),
    _LispConfiguredLocatorRlocDecapOctets_Type()
)
lispConfiguredLocatorRlocDecapOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispConfiguredLocatorRlocDecapOctets.setStatus("current")
if mibBuilder.loadTexts:
    lispConfiguredLocatorRlocDecapOctets.setDescription("The number of octets of LISP packets that were addressed to this RLOC and were decapsulated. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of configured RLOC being removed and replaced, which can be detected by observing the value of lispConfiguredLocatorRlocTimeStamp.")
_LispConfiguredLocatorRlocDecapPackets_Type = Counter64
_LispConfiguredLocatorRlocDecapPackets_Object = MibTableColumn
lispConfiguredLocatorRlocDecapPackets = _LispConfiguredLocatorRlocDecapPackets_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 8, 1, 7),
    _LispConfiguredLocatorRlocDecapPackets_Type()
)
lispConfiguredLocatorRlocDecapPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispConfiguredLocatorRlocDecapPackets.setStatus("current")
if mibBuilder.loadTexts:
    lispConfiguredLocatorRlocDecapPackets.setDescription("The number of LISP packets that were addressed to this RLOC and were decapsulated. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of configured RLOC being removed and replaced, which can be detected by observing the value of lispConfiguredLocatorRlocTimeStamp.")
_LispConfiguredLocatorRlocEncapOctets_Type = Counter64
_LispConfiguredLocatorRlocEncapOctets_Object = MibTableColumn
lispConfiguredLocatorRlocEncapOctets = _LispConfiguredLocatorRlocEncapOctets_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 8, 1, 8),
    _LispConfiguredLocatorRlocEncapOctets_Type()
)
lispConfiguredLocatorRlocEncapOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispConfiguredLocatorRlocEncapOctets.setStatus("current")
if mibBuilder.loadTexts:
    lispConfiguredLocatorRlocEncapOctets.setDescription("The number of octets of LISP packets that were encapsulated by this device using this RLOC address as the source. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of configured RLOC being removed and replaced, which can be detected by observing the value of lispConfiguredLocatorRlocTimeStamp.")
_LispConfiguredLocatorRlocEncapPackets_Type = Counter64
_LispConfiguredLocatorRlocEncapPackets_Object = MibTableColumn
lispConfiguredLocatorRlocEncapPackets = _LispConfiguredLocatorRlocEncapPackets_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 8, 1, 9),
    _LispConfiguredLocatorRlocEncapPackets_Type()
)
lispConfiguredLocatorRlocEncapPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispConfiguredLocatorRlocEncapPackets.setStatus("current")
if mibBuilder.loadTexts:
    lispConfiguredLocatorRlocEncapPackets.setDescription("The number of LISP packets that were encapsulated by this device using this RLOC address as the source. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of configured RLOC being removed and replaced, which can be detected by observing the value of lispConfiguredLocatorRlocTimeStamp.")
_LispEidRegistrationTable_Object = MibTable
lispEidRegistrationTable = _LispEidRegistrationTable_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 9)
)
if mibBuilder.loadTexts:
    lispEidRegistrationTable.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationTable.setReference("RFC 6833, Section 4.")
if mibBuilder.loadTexts:
    lispEidRegistrationTable.setDescription("This table provides the properties of each LISP EID-Prefix that is registered with this device when configured to be a Map-Server.")
_LispEidRegistrationEntry_Object = MibTableRow
lispEidRegistrationEntry = _LispEidRegistrationEntry_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 9, 1)
)
lispEidRegistrationEntry.setIndexNames(
    (0, "LISP-MIB", "lispEidRegistrationEidLength"),
    (0, "LISP-MIB", "lispEidRegistrationEid"),
)
if mibBuilder.loadTexts:
    lispEidRegistrationEntry.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationEntry.setDescription("An entry (conceptual row) in the lispEidRegistrationTable.")


class _LispEidRegistrationEidLength_Type(Integer32):
    """Custom type lispEidRegistrationEidLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 39),
    )


_LispEidRegistrationEidLength_Type.__name__ = "Integer32"
_LispEidRegistrationEidLength_Object = MibTableColumn
lispEidRegistrationEidLength = _LispEidRegistrationEidLength_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 9, 1, 1),
    _LispEidRegistrationEidLength_Type()
)
lispEidRegistrationEidLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispEidRegistrationEidLength.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationEidLength.setDescription("This object is used to get the octet-length of lispEidRegistrationEid.")
_LispEidRegistrationEid_Type = LispAddressType
_LispEidRegistrationEid_Object = MibTableColumn
lispEidRegistrationEid = _LispEidRegistrationEid_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 9, 1, 2),
    _LispEidRegistrationEid_Type()
)
lispEidRegistrationEid.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispEidRegistrationEid.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationEid.setDescription("The EID-Prefix that is being registered.")


class _LispEidRegistrationSiteName_Type(OctetString):
    """Custom type lispEidRegistrationSiteName based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 63),
    )


_LispEidRegistrationSiteName_Type.__name__ = "OctetString"
_LispEidRegistrationSiteName_Object = MibTableColumn
lispEidRegistrationSiteName = _LispEidRegistrationSiteName_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 9, 1, 3),
    _LispEidRegistrationSiteName_Type()
)
lispEidRegistrationSiteName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispEidRegistrationSiteName.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationSiteName.setDescription("Site name used by a Map-Server to distinguish different LISP sites that are registering with it.")


class _LispEidRegistrationSiteDescription_Type(OctetString):
    """Custom type lispEidRegistrationSiteDescription based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_LispEidRegistrationSiteDescription_Type.__name__ = "OctetString"
_LispEidRegistrationSiteDescription_Object = MibTableColumn
lispEidRegistrationSiteDescription = _LispEidRegistrationSiteDescription_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 9, 1, 4),
    _LispEidRegistrationSiteDescription_Type()
)
lispEidRegistrationSiteDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispEidRegistrationSiteDescription.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationSiteDescription.setDescription("Description for a site name used by a Map-Server. The EID prefix that is being registered belongs to this site.")
_LispEidRegistrationIsRegistered_Type = TruthValue
_LispEidRegistrationIsRegistered_Object = MibTableColumn
lispEidRegistrationIsRegistered = _LispEidRegistrationIsRegistered_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 9, 1, 5),
    _LispEidRegistrationIsRegistered_Type()
)
lispEidRegistrationIsRegistered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispEidRegistrationIsRegistered.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationIsRegistered.setDescription("Indicates the registration status of the given EID-Prefix. If this object is true, then it means the EID-Prefix is registered. The value false implies the EID-Prefix is not registered with the Map Server. There are multiple scenarios when this could happen like authentication failures, routing problems, misconfigs to name a few.")


class _LispEidRegistrationFirstTimeStamp_Type(TimeStamp):
    """Custom type lispEidRegistrationFirstTimeStamp based on TimeStamp"""
    defaultValue = 0


_LispEidRegistrationFirstTimeStamp_Type.__name__ = "TimeStamp"
_LispEidRegistrationFirstTimeStamp_Object = MibTableColumn
lispEidRegistrationFirstTimeStamp = _LispEidRegistrationFirstTimeStamp_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 9, 1, 6),
    _LispEidRegistrationFirstTimeStamp_Type()
)
lispEidRegistrationFirstTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispEidRegistrationFirstTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationFirstTimeStamp.setDescription("The value of sysUpTime at which the first valid register message for the EID Prefix information represented by this entry was received by this device. If this information was present at the most recent reinitialization of the local management subsystem, then this object contains a zero value.")


class _LispEidRegistrationLastTimeStamp_Type(TimeStamp):
    """Custom type lispEidRegistrationLastTimeStamp based on TimeStamp"""
    defaultValue = 0


_LispEidRegistrationLastTimeStamp_Type.__name__ = "TimeStamp"
_LispEidRegistrationLastTimeStamp_Object = MibTableColumn
lispEidRegistrationLastTimeStamp = _LispEidRegistrationLastTimeStamp_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 9, 1, 7),
    _LispEidRegistrationLastTimeStamp_Type()
)
lispEidRegistrationLastTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispEidRegistrationLastTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationLastTimeStamp.setDescription("The value of sysUpTime at which the last valid register message for the EID Prefix information represented by this entry was received by this device. If this information was present at the most recent reinitialization of the local management subsystem, then this object contains a zero value.")


class _LispEidRegistrationLastRegisterSenderLength_Type(Integer32):
    """Custom type lispEidRegistrationLastRegisterSenderLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 39),
    )


_LispEidRegistrationLastRegisterSenderLength_Type.__name__ = "Integer32"
_LispEidRegistrationLastRegisterSenderLength_Object = MibTableColumn
lispEidRegistrationLastRegisterSenderLength = _LispEidRegistrationLastRegisterSenderLength_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 9, 1, 8),
    _LispEidRegistrationLastRegisterSenderLength_Type()
)
lispEidRegistrationLastRegisterSenderLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispEidRegistrationLastRegisterSenderLength.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationLastRegisterSenderLength.setDescription("This object is used to get the octet-length of lispEidRegistrationLastRegisterSender, the next object.")
_LispEidRegistrationLastRegisterSender_Type = LispAddressType
_LispEidRegistrationLastRegisterSender_Object = MibTableColumn
lispEidRegistrationLastRegisterSender = _LispEidRegistrationLastRegisterSender_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 9, 1, 9),
    _LispEidRegistrationLastRegisterSender_Type()
)
lispEidRegistrationLastRegisterSender.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispEidRegistrationLastRegisterSender.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationLastRegisterSender.setDescription("Source address of the last valid register message for the given EID-Prefix that was received by this device.")
_LispEidRegistrationAuthenticationErrors_Type = Counter64
_LispEidRegistrationAuthenticationErrors_Object = MibTableColumn
lispEidRegistrationAuthenticationErrors = _LispEidRegistrationAuthenticationErrors_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 9, 1, 10),
    _LispEidRegistrationAuthenticationErrors_Type()
)
lispEidRegistrationAuthenticationErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispEidRegistrationAuthenticationErrors.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationAuthenticationErrors.setDescription("Count of total authentication errors of map-registers received for the given EID-Prefix. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of site config changes, which can be detected by observing the value of lispEidRegistrationFirstTimeStamp.")
_LispEidRegistrationRlocsMismatch_Type = Counter64
_LispEidRegistrationRlocsMismatch_Object = MibTableColumn
lispEidRegistrationRlocsMismatch = _LispEidRegistrationRlocsMismatch_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 9, 1, 11),
    _LispEidRegistrationRlocsMismatch_Type()
)
lispEidRegistrationRlocsMismatch.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispEidRegistrationRlocsMismatch.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationRlocsMismatch.setDescription("Count of total map-registers received that had at least one RLOC that was not in the allowed list of RLOCs for the given EID-Prefix. Discontinuities in this monotonically increasing value occur at reinitialization of the management system. Discontinuities can also occur as a result of site config changes, which can be detected by observing the value of lispEidRegistrationFirstTimeStamp.")
_LispEidRegistrationEtrTable_Object = MibTable
lispEidRegistrationEtrTable = _LispEidRegistrationEtrTable_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 10)
)
if mibBuilder.loadTexts:
    lispEidRegistrationEtrTable.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationEtrTable.setReference("RFC 6830, Section 6.1.")
if mibBuilder.loadTexts:
    lispEidRegistrationEtrTable.setDescription("This table provides the properties of ETRs that register the given EID-Prefix with this device when configured to be a Map-Server.")
_LispEidRegistrationEtrEntry_Object = MibTableRow
lispEidRegistrationEtrEntry = _LispEidRegistrationEtrEntry_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 10, 1)
)
lispEidRegistrationEtrEntry.setIndexNames(
    (0, "LISP-MIB", "lispEidRegistrationEidLength"),
    (0, "LISP-MIB", "lispEidRegistrationEid"),
    (0, "LISP-MIB", "lispEidRegistrationEtrSenderLength"),
    (0, "LISP-MIB", "lispEidRegistrationEtrSender"),
)
if mibBuilder.loadTexts:
    lispEidRegistrationEtrEntry.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationEtrEntry.setDescription("An entry (conceptual row) in the lispEidRegistrationEtrTable.")


class _LispEidRegistrationEtrSenderLength_Type(Integer32):
    """Custom type lispEidRegistrationEtrSenderLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 39),
    )


_LispEidRegistrationEtrSenderLength_Type.__name__ = "Integer32"
_LispEidRegistrationEtrSenderLength_Object = MibTableColumn
lispEidRegistrationEtrSenderLength = _LispEidRegistrationEtrSenderLength_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 10, 1, 1),
    _LispEidRegistrationEtrSenderLength_Type()
)
lispEidRegistrationEtrSenderLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispEidRegistrationEtrSenderLength.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationEtrSenderLength.setDescription("This object is used to get the octet-length of lispEidRegistrationEtrSender.")
_LispEidRegistrationEtrSender_Type = LispAddressType
_LispEidRegistrationEtrSender_Object = MibTableColumn
lispEidRegistrationEtrSender = _LispEidRegistrationEtrSender_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 10, 1, 2),
    _LispEidRegistrationEtrSender_Type()
)
lispEidRegistrationEtrSender.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispEidRegistrationEtrSender.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationEtrSender.setDescription("Source address of the ETR that is sending valid register messages for this EID-Prefix to this device.")


class _LispEidRegistrationEtrLastTimeStamp_Type(TimeStamp):
    """Custom type lispEidRegistrationEtrLastTimeStamp based on TimeStamp"""
    defaultValue = 0


_LispEidRegistrationEtrLastTimeStamp_Type.__name__ = "TimeStamp"
_LispEidRegistrationEtrLastTimeStamp_Object = MibTableColumn
lispEidRegistrationEtrLastTimeStamp = _LispEidRegistrationEtrLastTimeStamp_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 10, 1, 3),
    _LispEidRegistrationEtrLastTimeStamp_Type()
)
lispEidRegistrationEtrLastTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispEidRegistrationEtrLastTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationEtrLastTimeStamp.setDescription("The value of sysUpTime at which the last valid register message from this ETR for the EID Prefix information represented by this entry was received by this device. If this information was present at the most recent reinitialization of the local management subsystem, then this object contains a zero value.")
_LispEidRegistrationEtrTtl_Type = Unsigned32
_LispEidRegistrationEtrTtl_Object = MibTableColumn
lispEidRegistrationEtrTtl = _LispEidRegistrationEtrTtl_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 10, 1, 4),
    _LispEidRegistrationEtrTtl_Type()
)
lispEidRegistrationEtrTtl.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispEidRegistrationEtrTtl.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationEtrTtl.setDescription("The Record TTL of the registering ETR device for this EID-Prefix.")
_LispEidRegistrationEtrProxyReply_Type = TruthValue
_LispEidRegistrationEtrProxyReply_Object = MibTableColumn
lispEidRegistrationEtrProxyReply = _LispEidRegistrationEtrProxyReply_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 10, 1, 5),
    _LispEidRegistrationEtrProxyReply_Type()
)
lispEidRegistrationEtrProxyReply.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispEidRegistrationEtrProxyReply.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationEtrProxyReply.setDescription("Indicates proxy-replying status of the registering ETR for this EID-Prefix. If this object is true, then it means the Map-Server can proxy-reply.")
_LispEidRegistrationEtrWantsMapNotify_Type = TruthValue
_LispEidRegistrationEtrWantsMapNotify_Object = MibTableColumn
lispEidRegistrationEtrWantsMapNotify = _LispEidRegistrationEtrWantsMapNotify_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 10, 1, 6),
    _LispEidRegistrationEtrWantsMapNotify_Type()
)
lispEidRegistrationEtrWantsMapNotify.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispEidRegistrationEtrWantsMapNotify.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationEtrWantsMapNotify.setDescription("Indicates whether the EID-Prefix wants Map-Notifications. If this object is true, then it means the EID-Prefix wants Map-Notifications.")
_LispEidRegistrationLocatorTable_Object = MibTable
lispEidRegistrationLocatorTable = _LispEidRegistrationLocatorTable_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 11)
)
if mibBuilder.loadTexts:
    lispEidRegistrationLocatorTable.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationLocatorTable.setReference("RFC 6830, Section 6.1.")
if mibBuilder.loadTexts:
    lispEidRegistrationLocatorTable.setDescription("This table provides the properties of all locators per LISP site that are served by this device when configured to be a Map-Server.")
_LispEidRegistrationLocatorEntry_Object = MibTableRow
lispEidRegistrationLocatorEntry = _LispEidRegistrationLocatorEntry_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 11, 1)
)
lispEidRegistrationLocatorEntry.setIndexNames(
    (0, "LISP-MIB", "lispEidRegistrationEidLength"),
    (0, "LISP-MIB", "lispEidRegistrationEid"),
    (0, "LISP-MIB", "lispEidRegistrationEtrSenderLength"),
    (0, "LISP-MIB", "lispEidRegistrationEtrSender"),
    (0, "LISP-MIB", "lispEidRegistrationLocatorRlocLength"),
    (0, "LISP-MIB", "lispEidRegistrationLocatorRloc"),
)
if mibBuilder.loadTexts:
    lispEidRegistrationLocatorEntry.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationLocatorEntry.setDescription("An entry (conceptual row) in the lispEidRegistrationLocatorTable.")


class _LispEidRegistrationLocatorRlocLength_Type(Integer32):
    """Custom type lispEidRegistrationLocatorRlocLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 39),
    )


_LispEidRegistrationLocatorRlocLength_Type.__name__ = "Integer32"
_LispEidRegistrationLocatorRlocLength_Object = MibTableColumn
lispEidRegistrationLocatorRlocLength = _LispEidRegistrationLocatorRlocLength_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 11, 1, 1),
    _LispEidRegistrationLocatorRlocLength_Type()
)
lispEidRegistrationLocatorRlocLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispEidRegistrationLocatorRlocLength.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationLocatorRlocLength.setDescription("This object is used to get the octet-length of lispEidRegistrationLocatorRloc.")
_LispEidRegistrationLocatorRloc_Type = LispAddressType
_LispEidRegistrationLocatorRloc_Object = MibTableColumn
lispEidRegistrationLocatorRloc = _LispEidRegistrationLocatorRloc_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 11, 1, 2),
    _LispEidRegistrationLocatorRloc_Type()
)
lispEidRegistrationLocatorRloc.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispEidRegistrationLocatorRloc.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationLocatorRloc.setDescription("The locator of the given EID-Prefix being registered by the given ETR with this device.")


class _LispEidRegistrationLocatorRlocState_Type(Integer32):
    """Custom type lispEidRegistrationLocatorRlocState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )


_LispEidRegistrationLocatorRlocState_Type.__name__ = "Integer32"
_LispEidRegistrationLocatorRlocState_Object = MibTableColumn
lispEidRegistrationLocatorRlocState = _LispEidRegistrationLocatorRlocState_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 11, 1, 3),
    _LispEidRegistrationLocatorRlocState_Type()
)
lispEidRegistrationLocatorRlocState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispEidRegistrationLocatorRlocState.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationLocatorRlocState.setDescription("The cached state of this RLOC received in map-register from the ETR by the device, in the capacity of a Map-Server. Value 1 refers to up, value 2 refers to down.")
_LispEidRegistrationLocatorIsLocal_Type = TruthValue
_LispEidRegistrationLocatorIsLocal_Object = MibTableColumn
lispEidRegistrationLocatorIsLocal = _LispEidRegistrationLocatorIsLocal_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 11, 1, 4),
    _LispEidRegistrationLocatorIsLocal_Type()
)
lispEidRegistrationLocatorIsLocal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispEidRegistrationLocatorIsLocal.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationLocatorIsLocal.setDescription("Indicates if the given locator is local to the registering ETR. If this object is true, it means the locator is local.")


class _LispEidRegistrationLocatorPriority_Type(Integer32):
    """Custom type lispEidRegistrationLocatorPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_LispEidRegistrationLocatorPriority_Type.__name__ = "Integer32"
_LispEidRegistrationLocatorPriority_Object = MibTableColumn
lispEidRegistrationLocatorPriority = _LispEidRegistrationLocatorPriority_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 11, 1, 5),
    _LispEidRegistrationLocatorPriority_Type()
)
lispEidRegistrationLocatorPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispEidRegistrationLocatorPriority.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationLocatorPriority.setDescription("The unicast priority of the RLOC for this EID-Prefix in the register message sent by the given ETR.")


class _LispEidRegistrationLocatorWeight_Type(Integer32):
    """Custom type lispEidRegistrationLocatorWeight based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_LispEidRegistrationLocatorWeight_Type.__name__ = "Integer32"
_LispEidRegistrationLocatorWeight_Object = MibTableColumn
lispEidRegistrationLocatorWeight = _LispEidRegistrationLocatorWeight_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 11, 1, 6),
    _LispEidRegistrationLocatorWeight_Type()
)
lispEidRegistrationLocatorWeight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispEidRegistrationLocatorWeight.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationLocatorWeight.setDescription("The unicast weight of the RLOC for this EID-Prefix in the register message sent by the given ETR.")


class _LispEidRegistrationLocatorMPriority_Type(Integer32):
    """Custom type lispEidRegistrationLocatorMPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_LispEidRegistrationLocatorMPriority_Type.__name__ = "Integer32"
_LispEidRegistrationLocatorMPriority_Object = MibTableColumn
lispEidRegistrationLocatorMPriority = _LispEidRegistrationLocatorMPriority_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 11, 1, 7),
    _LispEidRegistrationLocatorMPriority_Type()
)
lispEidRegistrationLocatorMPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispEidRegistrationLocatorMPriority.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationLocatorMPriority.setDescription("The multicast priority of the RLOC for this EID-Prefix in the register message sent by the given ETR.")


class _LispEidRegistrationLocatorMWeight_Type(Integer32):
    """Custom type lispEidRegistrationLocatorMWeight based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_LispEidRegistrationLocatorMWeight_Type.__name__ = "Integer32"
_LispEidRegistrationLocatorMWeight_Object = MibTableColumn
lispEidRegistrationLocatorMWeight = _LispEidRegistrationLocatorMWeight_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 11, 1, 8),
    _LispEidRegistrationLocatorMWeight_Type()
)
lispEidRegistrationLocatorMWeight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispEidRegistrationLocatorMWeight.setStatus("current")
if mibBuilder.loadTexts:
    lispEidRegistrationLocatorMWeight.setDescription("The multicast weight of the RLOC for this EID-Prefix in the register message sent by the given ETR.")
_LispUseMapServerTable_Object = MibTable
lispUseMapServerTable = _LispUseMapServerTable_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 12)
)
if mibBuilder.loadTexts:
    lispUseMapServerTable.setStatus("current")
if mibBuilder.loadTexts:
    lispUseMapServerTable.setReference("RFC 6833, Section 4.3.")
if mibBuilder.loadTexts:
    lispUseMapServerTable.setDescription("This table provides the properties of the Map-Server(s) with which this device is configured to register.")
_LispUseMapServerEntry_Object = MibTableRow
lispUseMapServerEntry = _LispUseMapServerEntry_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 12, 1)
)
lispUseMapServerEntry.setIndexNames(
    (0, "LISP-MIB", "lispUseMapServerAddressLength"),
    (0, "LISP-MIB", "lispUseMapServerAddress"),
)
if mibBuilder.loadTexts:
    lispUseMapServerEntry.setStatus("current")
if mibBuilder.loadTexts:
    lispUseMapServerEntry.setDescription("An entry (conceptual row) in the lispUseMapServerTable.")


class _LispUseMapServerAddressLength_Type(Integer32):
    """Custom type lispUseMapServerAddressLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 39),
    )


_LispUseMapServerAddressLength_Type.__name__ = "Integer32"
_LispUseMapServerAddressLength_Object = MibTableColumn
lispUseMapServerAddressLength = _LispUseMapServerAddressLength_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 12, 1, 1),
    _LispUseMapServerAddressLength_Type()
)
lispUseMapServerAddressLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispUseMapServerAddressLength.setStatus("current")
if mibBuilder.loadTexts:
    lispUseMapServerAddressLength.setDescription("This object is used to get the octet-length of lispUseMapServerAddress.")
_LispUseMapServerAddress_Type = LispAddressType
_LispUseMapServerAddress_Object = MibTableColumn
lispUseMapServerAddress = _LispUseMapServerAddress_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 12, 1, 2),
    _LispUseMapServerAddress_Type()
)
lispUseMapServerAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispUseMapServerAddress.setStatus("current")
if mibBuilder.loadTexts:
    lispUseMapServerAddress.setDescription("Address of a Map-Server configured on this device.")


class _LispUseMapServerState_Type(Integer32):
    """Custom type lispUseMapServerState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("unreachable", 3))
    )


_LispUseMapServerState_Type.__name__ = "Integer32"
_LispUseMapServerState_Object = MibTableColumn
lispUseMapServerState = _LispUseMapServerState_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 12, 1, 3),
    _LispUseMapServerState_Type()
)
lispUseMapServerState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispUseMapServerState.setStatus("current")
if mibBuilder.loadTexts:
    lispUseMapServerState.setDescription("State of this Map-Server configured on this device (1 = Map-Server is up; 2 = Map-Server is down).")
_LispUseMapResolverTable_Object = MibTable
lispUseMapResolverTable = _LispUseMapResolverTable_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 13)
)
if mibBuilder.loadTexts:
    lispUseMapResolverTable.setStatus("current")
if mibBuilder.loadTexts:
    lispUseMapResolverTable.setReference("RFC 6833, Section 4.4.")
if mibBuilder.loadTexts:
    lispUseMapResolverTable.setDescription("This table provides the properties of the Map-Resolver(s) this device is configured to use.")
_LispUseMapResolverEntry_Object = MibTableRow
lispUseMapResolverEntry = _LispUseMapResolverEntry_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 13, 1)
)
lispUseMapResolverEntry.setIndexNames(
    (0, "LISP-MIB", "lispUseMapResolverAddressLength"),
    (0, "LISP-MIB", "lispUseMapResolverAddress"),
)
if mibBuilder.loadTexts:
    lispUseMapResolverEntry.setStatus("current")
if mibBuilder.loadTexts:
    lispUseMapResolverEntry.setDescription("An entry (conceptual row) in the lispUseMapResolverTable.")


class _LispUseMapResolverAddressLength_Type(Integer32):
    """Custom type lispUseMapResolverAddressLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 39),
    )


_LispUseMapResolverAddressLength_Type.__name__ = "Integer32"
_LispUseMapResolverAddressLength_Object = MibTableColumn
lispUseMapResolverAddressLength = _LispUseMapResolverAddressLength_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 13, 1, 1),
    _LispUseMapResolverAddressLength_Type()
)
lispUseMapResolverAddressLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispUseMapResolverAddressLength.setStatus("current")
if mibBuilder.loadTexts:
    lispUseMapResolverAddressLength.setDescription("This object is used to get the octet-length of lispUseMapResolverAddress.")
_LispUseMapResolverAddress_Type = LispAddressType
_LispUseMapResolverAddress_Object = MibTableColumn
lispUseMapResolverAddress = _LispUseMapResolverAddress_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 13, 1, 2),
    _LispUseMapResolverAddress_Type()
)
lispUseMapResolverAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispUseMapResolverAddress.setStatus("current")
if mibBuilder.loadTexts:
    lispUseMapResolverAddress.setDescription("Address of Map-Resolver configured on this device.")


class _LispUseMapResolverState_Type(Integer32):
    """Custom type lispUseMapResolverState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2))
    )


_LispUseMapResolverState_Type.__name__ = "Integer32"
_LispUseMapResolverState_Object = MibTableColumn
lispUseMapResolverState = _LispUseMapResolverState_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 13, 1, 3),
    _LispUseMapResolverState_Type()
)
lispUseMapResolverState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispUseMapResolverState.setStatus("current")
if mibBuilder.loadTexts:
    lispUseMapResolverState.setDescription("State of this Map-Resolver configured on this device (1 = Map-Resolver is up; 2 = Map-Resolver is down).")
_LispUseProxyEtrTable_Object = MibTable
lispUseProxyEtrTable = _LispUseProxyEtrTable_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 14)
)
if mibBuilder.loadTexts:
    lispUseProxyEtrTable.setStatus("current")
if mibBuilder.loadTexts:
    lispUseProxyEtrTable.setReference("RFC 6830, Section 6.")
if mibBuilder.loadTexts:
    lispUseProxyEtrTable.setDescription("This table provides the properties of all Proxy ETRs that this device is configured to use.")
_LispUseProxyEtrEntry_Object = MibTableRow
lispUseProxyEtrEntry = _LispUseProxyEtrEntry_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 14, 1)
)
lispUseProxyEtrEntry.setIndexNames(
    (0, "LISP-MIB", "lispUseProxyEtrAddressLength"),
    (0, "LISP-MIB", "lispUseProxyEtrAddress"),
)
if mibBuilder.loadTexts:
    lispUseProxyEtrEntry.setStatus("current")
if mibBuilder.loadTexts:
    lispUseProxyEtrEntry.setDescription("An entry (conceptual row) in the lispUseProxyEtrTable.")


class _LispUseProxyEtrAddressLength_Type(Integer32):
    """Custom type lispUseProxyEtrAddressLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 39),
    )


_LispUseProxyEtrAddressLength_Type.__name__ = "Integer32"
_LispUseProxyEtrAddressLength_Object = MibTableColumn
lispUseProxyEtrAddressLength = _LispUseProxyEtrAddressLength_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 14, 1, 1),
    _LispUseProxyEtrAddressLength_Type()
)
lispUseProxyEtrAddressLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispUseProxyEtrAddressLength.setStatus("current")
if mibBuilder.loadTexts:
    lispUseProxyEtrAddressLength.setDescription("This object is used to get the octet-length of lispUseProxyEtrAddress.")
_LispUseProxyEtrAddress_Type = LispAddressType
_LispUseProxyEtrAddress_Object = MibTableColumn
lispUseProxyEtrAddress = _LispUseProxyEtrAddress_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 14, 1, 2),
    _LispUseProxyEtrAddress_Type()
)
lispUseProxyEtrAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lispUseProxyEtrAddress.setStatus("current")
if mibBuilder.loadTexts:
    lispUseProxyEtrAddress.setDescription("Address of Proxy ETR configured on this device.")


class _LispUseProxyEtrPriority_Type(Integer32):
    """Custom type lispUseProxyEtrPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_LispUseProxyEtrPriority_Type.__name__ = "Integer32"
_LispUseProxyEtrPriority_Object = MibTableColumn
lispUseProxyEtrPriority = _LispUseProxyEtrPriority_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 14, 1, 3),
    _LispUseProxyEtrPriority_Type()
)
lispUseProxyEtrPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispUseProxyEtrPriority.setStatus("current")
if mibBuilder.loadTexts:
    lispUseProxyEtrPriority.setDescription("The unicast priority of the PETR locator.")


class _LispUseProxyEtrWeight_Type(Integer32):
    """Custom type lispUseProxyEtrWeight based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_LispUseProxyEtrWeight_Type.__name__ = "Integer32"
_LispUseProxyEtrWeight_Object = MibTableColumn
lispUseProxyEtrWeight = _LispUseProxyEtrWeight_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 14, 1, 4),
    _LispUseProxyEtrWeight_Type()
)
lispUseProxyEtrWeight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispUseProxyEtrWeight.setStatus("current")
if mibBuilder.loadTexts:
    lispUseProxyEtrWeight.setDescription("The unicast weight of the PETR locator.")


class _LispUseProxyEtrMPriority_Type(Integer32):
    """Custom type lispUseProxyEtrMPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_LispUseProxyEtrMPriority_Type.__name__ = "Integer32"
_LispUseProxyEtrMPriority_Object = MibTableColumn
lispUseProxyEtrMPriority = _LispUseProxyEtrMPriority_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 14, 1, 5),
    _LispUseProxyEtrMPriority_Type()
)
lispUseProxyEtrMPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispUseProxyEtrMPriority.setStatus("current")
if mibBuilder.loadTexts:
    lispUseProxyEtrMPriority.setDescription("The multicast priority of the PETR locator.")


class _LispUseProxyEtrMWeight_Type(Integer32):
    """Custom type lispUseProxyEtrMWeight based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_LispUseProxyEtrMWeight_Type.__name__ = "Integer32"
_LispUseProxyEtrMWeight_Object = MibTableColumn
lispUseProxyEtrMWeight = _LispUseProxyEtrMWeight_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 14, 1, 6),
    _LispUseProxyEtrMWeight_Type()
)
lispUseProxyEtrMWeight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispUseProxyEtrMWeight.setStatus("current")
if mibBuilder.loadTexts:
    lispUseProxyEtrMWeight.setDescription("The multicast weight of the PETR locator.")


class _LispUseProxyEtrState_Type(Integer32):
    """Custom type lispUseProxyEtrState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("down", 0),
          ("up", 1))
    )


_LispUseProxyEtrState_Type.__name__ = "Integer32"
_LispUseProxyEtrState_Object = MibTableColumn
lispUseProxyEtrState = _LispUseProxyEtrState_Object(
    (1, 3, 6, 1, 2, 1, 220, 1, 14, 1, 7),
    _LispUseProxyEtrState_Type()
)
lispUseProxyEtrState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lispUseProxyEtrState.setStatus("current")
if mibBuilder.loadTexts:
    lispUseProxyEtrState.setDescription("State of this Proxy ETR configured on this device (0 = Proxy ETR is down; 1 = Proxy ETR is up).")
_LispConformance_ObjectIdentity = ObjectIdentity
lispConformance = _LispConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 220, 2)
)
_LispCompliances_ObjectIdentity = ObjectIdentity
lispCompliances = _LispCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 220, 2, 1)
)
_LispGroups_ObjectIdentity = ObjectIdentity
lispGroups = _LispGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 220, 2, 2)
)

# Managed Objects groups

lispMIBEtrGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 220, 2, 2, 1)
)
lispMIBEtrGroup.setObjects(
      *(("LISP-MIB", "lispFeaturesEtrEnabled"),
        ("LISP-MIB", "lispMappingDatabaseLsb"),
        ("LISP-MIB", "lispMappingDatabaseLocatorRlocPriority"),
        ("LISP-MIB", "lispMappingDatabaseLocatorRlocWeight"),
        ("LISP-MIB", "lispMappingDatabaseLocatorRlocMPriority"),
        ("LISP-MIB", "lispMappingDatabaseLocatorRlocMWeight"),
        ("LISP-MIB", "lispMappingDatabaseLocatorRlocState"),
        ("LISP-MIB", "lispMappingDatabaseLocatorRlocLocal"),
        ("LISP-MIB", "lispConfiguredLocatorRlocState"),
        ("LISP-MIB", "lispConfiguredLocatorRlocLocal"),
        ("LISP-MIB", "lispUseMapServerState"))
)
if mibBuilder.loadTexts:
    lispMIBEtrGroup.setStatus("current")
if mibBuilder.loadTexts:
    lispMIBEtrGroup.setDescription("A collection of objects to support reporting of basic LISP ETR parameters.")

lispMIBItrGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 220, 2, 2, 2)
)
lispMIBItrGroup.setObjects(
      *(("LISP-MIB", "lispFeaturesItrEnabled"),
        ("LISP-MIB", "lispFeaturesMapCacheSize"),
        ("LISP-MIB", "lispMappingDatabaseLsb"),
        ("LISP-MIB", "lispMapCacheLocatorRlocPriority"),
        ("LISP-MIB", "lispMapCacheLocatorRlocWeight"),
        ("LISP-MIB", "lispMapCacheLocatorRlocMPriority"),
        ("LISP-MIB", "lispMapCacheLocatorRlocMWeight"),
        ("LISP-MIB", "lispMapCacheLocatorRlocState"),
        ("LISP-MIB", "lispMapCacheEidTimeStamp"),
        ("LISP-MIB", "lispMapCacheEidExpiryTime"),
        ("LISP-MIB", "lispUseMapResolverState"),
        ("LISP-MIB", "lispUseProxyEtrPriority"),
        ("LISP-MIB", "lispUseProxyEtrWeight"),
        ("LISP-MIB", "lispUseProxyEtrMPriority"),
        ("LISP-MIB", "lispUseProxyEtrMWeight"),
        ("LISP-MIB", "lispUseProxyEtrState"))
)
if mibBuilder.loadTexts:
    lispMIBItrGroup.setStatus("current")
if mibBuilder.loadTexts:
    lispMIBItrGroup.setDescription("A collection of objects to support reporting of basic LISP ITR parameters.")

lispMIBPetrGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 220, 2, 2, 3)
)
lispMIBPetrGroup.setObjects(
    ("LISP-MIB", "lispFeaturesProxyEtrEnabled")
)
if mibBuilder.loadTexts:
    lispMIBPetrGroup.setStatus("current")
if mibBuilder.loadTexts:
    lispMIBPetrGroup.setDescription("A collection of objects to support reporting of basic LISP Proxy-ETR parameters.")

lispMIBPitrGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 220, 2, 2, 4)
)
lispMIBPitrGroup.setObjects(
      *(("LISP-MIB", "lispFeaturesProxyItrEnabled"),
        ("LISP-MIB", "lispConfiguredLocatorRlocState"),
        ("LISP-MIB", "lispConfiguredLocatorRlocLocal"))
)
if mibBuilder.loadTexts:
    lispMIBPitrGroup.setStatus("current")
if mibBuilder.loadTexts:
    lispMIBPitrGroup.setDescription("A collection of objects to support reporting of basic LISP Proxy-ITR parameters.")

lispMIBMapServerGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 220, 2, 2, 5)
)
lispMIBMapServerGroup.setObjects(
      *(("LISP-MIB", "lispFeaturesMapServerEnabled"),
        ("LISP-MIB", "lispEidRegistrationIsRegistered"),
        ("LISP-MIB", "lispEidRegistrationLocatorRlocState"))
)
if mibBuilder.loadTexts:
    lispMIBMapServerGroup.setStatus("current")
if mibBuilder.loadTexts:
    lispMIBMapServerGroup.setDescription("A collection of objects to support reporting of basic LISP Map Server parameters.")

lispMIBMapResolverGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 220, 2, 2, 6)
)
lispMIBMapResolverGroup.setObjects(
    ("LISP-MIB", "lispFeaturesMapResolverEnabled")
)
if mibBuilder.loadTexts:
    lispMIBMapResolverGroup.setStatus("current")
if mibBuilder.loadTexts:
    lispMIBMapResolverGroup.setDescription("A collection of objects to support reporting of basic LISP Map Resolver parameters.")

lispMIBEtrExtendedGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 220, 2, 2, 7)
)
lispMIBEtrExtendedGroup.setObjects(
      *(("LISP-MIB", "lispFeaturesRlocProbeEnabled"),
        ("LISP-MIB", "lispFeaturesEtrAcceptMapDataEnabled"),
        ("LISP-MIB", "lispFeaturesEtrAcceptMapDataVerifyEnabled"),
        ("LISP-MIB", "lispMappingDatabaseEidPartitioned"))
)
if mibBuilder.loadTexts:
    lispMIBEtrExtendedGroup.setStatus("current")
if mibBuilder.loadTexts:
    lispMIBEtrExtendedGroup.setDescription("A collection of objects to support reporting of LISP features and properties on ETRs.")

lispMIBItrExtendedGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 220, 2, 2, 8)
)
lispMIBItrExtendedGroup.setObjects(
      *(("LISP-MIB", "lispFeaturesRlocProbeEnabled"),
        ("LISP-MIB", "lispMapCacheEidState"),
        ("LISP-MIB", "lispMapCacheEidAuthoritative"),
        ("LISP-MIB", "lispMapCacheLocatorRlocTimeStamp"),
        ("LISP-MIB", "lispMapCacheLocatorRlocLastPriorityChange"),
        ("LISP-MIB", "lispMapCacheLocatorRlocLastWeightChange"),
        ("LISP-MIB", "lispMapCacheLocatorRlocLastMPriorityChange"),
        ("LISP-MIB", "lispMapCacheLocatorRlocLastMWeightChange"),
        ("LISP-MIB", "lispMapCacheLocatorRlocLastStateChange"),
        ("LISP-MIB", "lispMapCacheLocatorRlocRtt"))
)
if mibBuilder.loadTexts:
    lispMIBItrExtendedGroup.setStatus("current")
if mibBuilder.loadTexts:
    lispMIBItrExtendedGroup.setDescription("A collection of objects to support reporting of LISP features and properties on ITRs.")

lispMIBMapServerExtendedGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 220, 2, 2, 9)
)
lispMIBMapServerExtendedGroup.setObjects(
      *(("LISP-MIB", "lispEidRegistrationSiteName"),
        ("LISP-MIB", "lispEidRegistrationSiteDescription"),
        ("LISP-MIB", "lispEidRegistrationIsRegistered"),
        ("LISP-MIB", "lispEidRegistrationFirstTimeStamp"),
        ("LISP-MIB", "lispEidRegistrationLastTimeStamp"),
        ("LISP-MIB", "lispEidRegistrationLastRegisterSenderLength"),
        ("LISP-MIB", "lispEidRegistrationLastRegisterSender"),
        ("LISP-MIB", "lispEidRegistrationEtrLastTimeStamp"),
        ("LISP-MIB", "lispEidRegistrationEtrTtl"),
        ("LISP-MIB", "lispEidRegistrationEtrProxyReply"),
        ("LISP-MIB", "lispEidRegistrationEtrWantsMapNotify"),
        ("LISP-MIB", "lispEidRegistrationLocatorIsLocal"),
        ("LISP-MIB", "lispEidRegistrationLocatorPriority"),
        ("LISP-MIB", "lispEidRegistrationLocatorWeight"),
        ("LISP-MIB", "lispEidRegistrationLocatorMPriority"),
        ("LISP-MIB", "lispEidRegistrationLocatorMWeight"))
)
if mibBuilder.loadTexts:
    lispMIBMapServerExtendedGroup.setStatus("current")
if mibBuilder.loadTexts:
    lispMIBMapServerExtendedGroup.setDescription("A collection of objects to support the reporting of LISP features and properties on Map Servers related to EID registrations.")

lispMIBTuningParametersGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 220, 2, 2, 10)
)
lispMIBTuningParametersGroup.setObjects(
      *(("LISP-MIB", "lispFeaturesMapCacheLimit"),
        ("LISP-MIB", "lispFeaturesEtrMapCacheTtl"))
)
if mibBuilder.loadTexts:
    lispMIBTuningParametersGroup.setStatus("current")
if mibBuilder.loadTexts:
    lispMIBTuningParametersGroup.setDescription("A collection of objects used to support the reporting of parameters used to control LISP behavior and to tune performance.")

lispMIBEncapStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 220, 2, 2, 11)
)
lispMIBEncapStatisticsGroup.setObjects(
      *(("LISP-MIB", "lispMappingDatabaseTimeStamp"),
        ("LISP-MIB", "lispMappingDatabaseEncapOctets"),
        ("LISP-MIB", "lispMappingDatabaseEncapPackets"),
        ("LISP-MIB", "lispMappingDatabaseLocatorRlocTimeStamp"),
        ("LISP-MIB", "lispMappingDatabaseLocatorRlocEncapOctets"),
        ("LISP-MIB", "lispMappingDatabaseLocatorRlocEncapPackets"),
        ("LISP-MIB", "lispMapCacheEidTimeStamp"),
        ("LISP-MIB", "lispMapCacheEidEncapOctets"),
        ("LISP-MIB", "lispMapCacheEidEncapPackets"),
        ("LISP-MIB", "lispMapCacheLocatorRlocTimeStamp"),
        ("LISP-MIB", "lispMapCacheLocatorRlocEncapOctets"),
        ("LISP-MIB", "lispMapCacheLocatorRlocEncapPackets"),
        ("LISP-MIB", "lispConfiguredLocatorRlocTimeStamp"),
        ("LISP-MIB", "lispConfiguredLocatorRlocEncapOctets"),
        ("LISP-MIB", "lispConfiguredLocatorRlocEncapPackets"))
)
if mibBuilder.loadTexts:
    lispMIBEncapStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    lispMIBEncapStatisticsGroup.setDescription("A collection of objects used to support the reporting of LISP encapsulation statistics for the device.")

lispMIBDecapStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 220, 2, 2, 12)
)
lispMIBDecapStatisticsGroup.setObjects(
      *(("LISP-MIB", "lispMappingDatabaseTimeStamp"),
        ("LISP-MIB", "lispMappingDatabaseDecapOctets"),
        ("LISP-MIB", "lispMappingDatabaseDecapPackets"),
        ("LISP-MIB", "lispMappingDatabaseLocatorRlocTimeStamp"),
        ("LISP-MIB", "lispMappingDatabaseLocatorRlocDecapOctets"),
        ("LISP-MIB", "lispMappingDatabaseLocatorRlocDecapPackets"),
        ("LISP-MIB", "lispMapCacheEidTimeStamp"),
        ("LISP-MIB", "lispMapCacheEidDecapOctets"),
        ("LISP-MIB", "lispMapCacheEidDecapPackets"),
        ("LISP-MIB", "lispMapCacheLocatorRlocTimeStamp"),
        ("LISP-MIB", "lispMapCacheLocatorRlocDecapOctets"),
        ("LISP-MIB", "lispMapCacheLocatorRlocDecapPackets"),
        ("LISP-MIB", "lispConfiguredLocatorRlocTimeStamp"),
        ("LISP-MIB", "lispConfiguredLocatorRlocDecapOctets"),
        ("LISP-MIB", "lispConfiguredLocatorRlocDecapPackets"))
)
if mibBuilder.loadTexts:
    lispMIBDecapStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    lispMIBDecapStatisticsGroup.setDescription("A collection of objects used to support the reporting of LISP decapsulation statistics for the device.")

lispMIBDiagnosticsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 220, 2, 2, 13)
)
lispMIBDiagnosticsGroup.setObjects(
      *(("LISP-MIB", "lispFeaturesRouterTimeStamp"),
        ("LISP-MIB", "lispGlobalStatsMapRequestsIn"),
        ("LISP-MIB", "lispGlobalStatsMapRequestsOut"),
        ("LISP-MIB", "lispGlobalStatsMapRepliesIn"),
        ("LISP-MIB", "lispGlobalStatsMapRepliesOut"),
        ("LISP-MIB", "lispGlobalStatsMapRegistersIn"),
        ("LISP-MIB", "lispGlobalStatsMapRegistersOut"),
        ("LISP-MIB", "lispEidRegistrationAuthenticationErrors"),
        ("LISP-MIB", "lispEidRegistrationRlocsMismatch"))
)
if mibBuilder.loadTexts:
    lispMIBDiagnosticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    lispMIBDiagnosticsGroup.setDescription("A collection of objects used to support the reporting of additional diagnostics related to the LISP control-plane state of a LISP device.")

lispMIBVrfGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 220, 2, 2, 14)
)
lispMIBVrfGroup.setObjects(
    ("LISP-MIB", "lispIidToVrfName")
)
if mibBuilder.loadTexts:
    lispMIBVrfGroup.setStatus("current")
if mibBuilder.loadTexts:
    lispMIBVrfGroup.setDescription("A collection of objects used to support reporting of VRF-related information on a LISP device.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

lispMIBComplianceEtr = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 220, 2, 1, 1)
)
lispMIBComplianceEtr.setObjects(
      *(("LISP-MIB", "lispMIBEtrGroup"),
        ("LISP-MIB", "lispMIBItrGroup"),
        ("LISP-MIB", "lispMIBPetrGroup"),
        ("LISP-MIB", "lispMIBPitrGroup"),
        ("LISP-MIB", "lispMIBMapServerGroup"),
        ("LISP-MIB", "lispMIBMapResolverGroup"),
        ("LISP-MIB", "lispMIBEtrExtendedGroup"),
        ("LISP-MIB", "lispMIBItrExtendedGroup"),
        ("LISP-MIB", "lispMIBMapServerExtendedGroup"),
        ("LISP-MIB", "lispMIBTuningParametersGroup"),
        ("LISP-MIB", "lispMIBEncapStatisticsGroup"),
        ("LISP-MIB", "lispMIBDecapStatisticsGroup"),
        ("LISP-MIB", "lispMIBDiagnosticsGroup"),
        ("LISP-MIB", "lispMIBVrfGroup"))
)
if mibBuilder.loadTexts:
    lispMIBComplianceEtr.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    lispMIBComplianceEtr.setDescription("The compliance statement for LISP ETRs. It conveys whether the device supports the ETR feature, and, if so, the relevant state associated with that feature.")

lispMIBComplianceItr = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 220, 2, 1, 2)
)
lispMIBComplianceItr.setObjects(
      *(("LISP-MIB", "lispMIBItrGroup"),
        ("LISP-MIB", "lispMIBEtrGroup"),
        ("LISP-MIB", "lispMIBPetrGroup"),
        ("LISP-MIB", "lispMIBPitrGroup"),
        ("LISP-MIB", "lispMIBMapServerGroup"),
        ("LISP-MIB", "lispMIBMapResolverGroup"),
        ("LISP-MIB", "lispMIBEtrExtendedGroup"),
        ("LISP-MIB", "lispMIBItrExtendedGroup"),
        ("LISP-MIB", "lispMIBMapServerExtendedGroup"),
        ("LISP-MIB", "lispMIBTuningParametersGroup"),
        ("LISP-MIB", "lispMIBEncapStatisticsGroup"),
        ("LISP-MIB", "lispMIBDecapStatisticsGroup"),
        ("LISP-MIB", "lispMIBDiagnosticsGroup"),
        ("LISP-MIB", "lispMIBVrfGroup"))
)
if mibBuilder.loadTexts:
    lispMIBComplianceItr.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    lispMIBComplianceItr.setDescription("The compliance statement for LISP ITRs. It conveys whether the device supports the ITR feature, and, if so, the relevant state associated with that feature.")

lispMIBCompliancePetr = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 220, 2, 1, 3)
)
lispMIBCompliancePetr.setObjects(
      *(("LISP-MIB", "lispMIBPetrGroup"),
        ("LISP-MIB", "lispMIBEtrGroup"),
        ("LISP-MIB", "lispMIBItrGroup"),
        ("LISP-MIB", "lispMIBPitrGroup"),
        ("LISP-MIB", "lispMIBMapServerGroup"),
        ("LISP-MIB", "lispMIBMapResolverGroup"),
        ("LISP-MIB", "lispMIBEtrExtendedGroup"),
        ("LISP-MIB", "lispMIBItrExtendedGroup"),
        ("LISP-MIB", "lispMIBMapServerExtendedGroup"),
        ("LISP-MIB", "lispMIBTuningParametersGroup"),
        ("LISP-MIB", "lispMIBEncapStatisticsGroup"),
        ("LISP-MIB", "lispMIBDecapStatisticsGroup"),
        ("LISP-MIB", "lispMIBDiagnosticsGroup"),
        ("LISP-MIB", "lispMIBVrfGroup"))
)
if mibBuilder.loadTexts:
    lispMIBCompliancePetr.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    lispMIBCompliancePetr.setDescription("The compliance statement for LISP Proxy-ETRs. It conveys whether the device supports the Proxy-ETR feature, and, if so, the relevant state associated with that feature.")

lispMIBCompliancePitr = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 220, 2, 1, 4)
)
lispMIBCompliancePitr.setObjects(
      *(("LISP-MIB", "lispMIBPitrGroup"),
        ("LISP-MIB", "lispMIBEtrGroup"),
        ("LISP-MIB", "lispMIBItrGroup"),
        ("LISP-MIB", "lispMIBPetrGroup"),
        ("LISP-MIB", "lispMIBMapServerGroup"),
        ("LISP-MIB", "lispMIBMapResolverGroup"),
        ("LISP-MIB", "lispMIBEtrExtendedGroup"),
        ("LISP-MIB", "lispMIBItrExtendedGroup"),
        ("LISP-MIB", "lispMIBMapServerExtendedGroup"),
        ("LISP-MIB", "lispMIBTuningParametersGroup"),
        ("LISP-MIB", "lispMIBEncapStatisticsGroup"),
        ("LISP-MIB", "lispMIBDecapStatisticsGroup"),
        ("LISP-MIB", "lispMIBDiagnosticsGroup"),
        ("LISP-MIB", "lispMIBVrfGroup"))
)
if mibBuilder.loadTexts:
    lispMIBCompliancePitr.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    lispMIBCompliancePitr.setDescription("The compliance statement for LISP Proxy-ITRs. It conveys whether the device supports the Proxy-ITR feature, and, if so, the relevant state associated with that feature.")

lispMIBComplianceMapServer = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 220, 2, 1, 5)
)
lispMIBComplianceMapServer.setObjects(
      *(("LISP-MIB", "lispMIBMapServerGroup"),
        ("LISP-MIB", "lispMIBEtrGroup"),
        ("LISP-MIB", "lispMIBItrGroup"),
        ("LISP-MIB", "lispMIBPetrGroup"),
        ("LISP-MIB", "lispMIBPitrGroup"),
        ("LISP-MIB", "lispMIBMapResolverGroup"),
        ("LISP-MIB", "lispMIBEtrExtendedGroup"),
        ("LISP-MIB", "lispMIBItrExtendedGroup"),
        ("LISP-MIB", "lispMIBMapServerExtendedGroup"),
        ("LISP-MIB", "lispMIBTuningParametersGroup"),
        ("LISP-MIB", "lispMIBEncapStatisticsGroup"),
        ("LISP-MIB", "lispMIBDecapStatisticsGroup"),
        ("LISP-MIB", "lispMIBDiagnosticsGroup"),
        ("LISP-MIB", "lispMIBVrfGroup"))
)
if mibBuilder.loadTexts:
    lispMIBComplianceMapServer.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    lispMIBComplianceMapServer.setDescription("The compliance statement for LISP Map Servers. It conveys whether the device supports the Map Server feature, and, if so, the relevant state associated with that feature.")

lispMIBComplianceMapResolver = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 220, 2, 1, 6)
)
lispMIBComplianceMapResolver.setObjects(
      *(("LISP-MIB", "lispMIBMapResolverGroup"),
        ("LISP-MIB", "lispMIBEtrGroup"),
        ("LISP-MIB", "lispMIBItrGroup"),
        ("LISP-MIB", "lispMIBPetrGroup"),
        ("LISP-MIB", "lispMIBPitrGroup"),
        ("LISP-MIB", "lispMIBMapServerGroup"),
        ("LISP-MIB", "lispMIBEtrExtendedGroup"),
        ("LISP-MIB", "lispMIBItrExtendedGroup"),
        ("LISP-MIB", "lispMIBMapServerExtendedGroup"),
        ("LISP-MIB", "lispMIBTuningParametersGroup"),
        ("LISP-MIB", "lispMIBEncapStatisticsGroup"),
        ("LISP-MIB", "lispMIBDecapStatisticsGroup"),
        ("LISP-MIB", "lispMIBDiagnosticsGroup"),
        ("LISP-MIB", "lispMIBVrfGroup"))
)
if mibBuilder.loadTexts:
    lispMIBComplianceMapResolver.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    lispMIBComplianceMapResolver.setDescription("The compliance statement for LISP Map Resolvers. It conveys whether the device supports the Map Resolver feature, and, if so, the relevant state associated with that feature.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "LISP-MIB",
    **{"LispAddressType": LispAddressType,
       "lispMIB": lispMIB,
       "lispObjects": lispObjects,
       "lispFeaturesTable": lispFeaturesTable,
       "lispFeaturesEntry": lispFeaturesEntry,
       "lispFeaturesInstanceID": lispFeaturesInstanceID,
       "lispFeaturesAddressFamily": lispFeaturesAddressFamily,
       "lispFeaturesItrEnabled": lispFeaturesItrEnabled,
       "lispFeaturesEtrEnabled": lispFeaturesEtrEnabled,
       "lispFeaturesProxyItrEnabled": lispFeaturesProxyItrEnabled,
       "lispFeaturesProxyEtrEnabled": lispFeaturesProxyEtrEnabled,
       "lispFeaturesMapServerEnabled": lispFeaturesMapServerEnabled,
       "lispFeaturesMapResolverEnabled": lispFeaturesMapResolverEnabled,
       "lispFeaturesMapCacheSize": lispFeaturesMapCacheSize,
       "lispFeaturesMapCacheLimit": lispFeaturesMapCacheLimit,
       "lispFeaturesEtrMapCacheTtl": lispFeaturesEtrMapCacheTtl,
       "lispFeaturesRlocProbeEnabled": lispFeaturesRlocProbeEnabled,
       "lispFeaturesEtrAcceptMapDataEnabled": lispFeaturesEtrAcceptMapDataEnabled,
       "lispFeaturesEtrAcceptMapDataVerifyEnabled": lispFeaturesEtrAcceptMapDataVerifyEnabled,
       "lispFeaturesRouterTimeStamp": lispFeaturesRouterTimeStamp,
       "lispIidToVrfTable": lispIidToVrfTable,
       "lispIidToVrfEntry": lispIidToVrfEntry,
       "lispIidToVrfName": lispIidToVrfName,
       "lispGlobalStatsTable": lispGlobalStatsTable,
       "lispGlobalStatsEntry": lispGlobalStatsEntry,
       "lispGlobalStatsMapRequestsIn": lispGlobalStatsMapRequestsIn,
       "lispGlobalStatsMapRequestsOut": lispGlobalStatsMapRequestsOut,
       "lispGlobalStatsMapRepliesIn": lispGlobalStatsMapRepliesIn,
       "lispGlobalStatsMapRepliesOut": lispGlobalStatsMapRepliesOut,
       "lispGlobalStatsMapRegistersIn": lispGlobalStatsMapRegistersIn,
       "lispGlobalStatsMapRegistersOut": lispGlobalStatsMapRegistersOut,
       "lispMappingDatabaseTable": lispMappingDatabaseTable,
       "lispMappingDatabaseEntry": lispMappingDatabaseEntry,
       "lispMappingDatabaseEidLength": lispMappingDatabaseEidLength,
       "lispMappingDatabaseEid": lispMappingDatabaseEid,
       "lispMappingDatabaseLsb": lispMappingDatabaseLsb,
       "lispMappingDatabaseEidPartitioned": lispMappingDatabaseEidPartitioned,
       "lispMappingDatabaseTimeStamp": lispMappingDatabaseTimeStamp,
       "lispMappingDatabaseDecapOctets": lispMappingDatabaseDecapOctets,
       "lispMappingDatabaseDecapPackets": lispMappingDatabaseDecapPackets,
       "lispMappingDatabaseEncapOctets": lispMappingDatabaseEncapOctets,
       "lispMappingDatabaseEncapPackets": lispMappingDatabaseEncapPackets,
       "lispMappingDatabaseLocatorTable": lispMappingDatabaseLocatorTable,
       "lispMappingDatabaseLocatorEntry": lispMappingDatabaseLocatorEntry,
       "lispMappingDatabaseLocatorRlocLength": lispMappingDatabaseLocatorRlocLength,
       "lispMappingDatabaseLocatorRloc": lispMappingDatabaseLocatorRloc,
       "lispMappingDatabaseLocatorRlocPriority": lispMappingDatabaseLocatorRlocPriority,
       "lispMappingDatabaseLocatorRlocWeight": lispMappingDatabaseLocatorRlocWeight,
       "lispMappingDatabaseLocatorRlocMPriority": lispMappingDatabaseLocatorRlocMPriority,
       "lispMappingDatabaseLocatorRlocMWeight": lispMappingDatabaseLocatorRlocMWeight,
       "lispMappingDatabaseLocatorRlocState": lispMappingDatabaseLocatorRlocState,
       "lispMappingDatabaseLocatorRlocLocal": lispMappingDatabaseLocatorRlocLocal,
       "lispMappingDatabaseLocatorRlocTimeStamp": lispMappingDatabaseLocatorRlocTimeStamp,
       "lispMappingDatabaseLocatorRlocDecapOctets": lispMappingDatabaseLocatorRlocDecapOctets,
       "lispMappingDatabaseLocatorRlocDecapPackets": lispMappingDatabaseLocatorRlocDecapPackets,
       "lispMappingDatabaseLocatorRlocEncapOctets": lispMappingDatabaseLocatorRlocEncapOctets,
       "lispMappingDatabaseLocatorRlocEncapPackets": lispMappingDatabaseLocatorRlocEncapPackets,
       "lispMapCacheTable": lispMapCacheTable,
       "lispMapCacheEntry": lispMapCacheEntry,
       "lispMapCacheEidLength": lispMapCacheEidLength,
       "lispMapCacheEid": lispMapCacheEid,
       "lispMapCacheEidTimeStamp": lispMapCacheEidTimeStamp,
       "lispMapCacheEidExpiryTime": lispMapCacheEidExpiryTime,
       "lispMapCacheEidState": lispMapCacheEidState,
       "lispMapCacheEidAuthoritative": lispMapCacheEidAuthoritative,
       "lispMapCacheEidDecapOctets": lispMapCacheEidDecapOctets,
       "lispMapCacheEidDecapPackets": lispMapCacheEidDecapPackets,
       "lispMapCacheEidEncapOctets": lispMapCacheEidEncapOctets,
       "lispMapCacheEidEncapPackets": lispMapCacheEidEncapPackets,
       "lispMapCacheLocatorTable": lispMapCacheLocatorTable,
       "lispMapCacheLocatorEntry": lispMapCacheLocatorEntry,
       "lispMapCacheLocatorRlocLength": lispMapCacheLocatorRlocLength,
       "lispMapCacheLocatorRloc": lispMapCacheLocatorRloc,
       "lispMapCacheLocatorRlocPriority": lispMapCacheLocatorRlocPriority,
       "lispMapCacheLocatorRlocWeight": lispMapCacheLocatorRlocWeight,
       "lispMapCacheLocatorRlocMPriority": lispMapCacheLocatorRlocMPriority,
       "lispMapCacheLocatorRlocMWeight": lispMapCacheLocatorRlocMWeight,
       "lispMapCacheLocatorRlocState": lispMapCacheLocatorRlocState,
       "lispMapCacheLocatorRlocTimeStamp": lispMapCacheLocatorRlocTimeStamp,
       "lispMapCacheLocatorRlocLastPriorityChange": lispMapCacheLocatorRlocLastPriorityChange,
       "lispMapCacheLocatorRlocLastWeightChange": lispMapCacheLocatorRlocLastWeightChange,
       "lispMapCacheLocatorRlocLastMPriorityChange": lispMapCacheLocatorRlocLastMPriorityChange,
       "lispMapCacheLocatorRlocLastMWeightChange": lispMapCacheLocatorRlocLastMWeightChange,
       "lispMapCacheLocatorRlocLastStateChange": lispMapCacheLocatorRlocLastStateChange,
       "lispMapCacheLocatorRlocRtt": lispMapCacheLocatorRlocRtt,
       "lispMapCacheLocatorRlocDecapOctets": lispMapCacheLocatorRlocDecapOctets,
       "lispMapCacheLocatorRlocDecapPackets": lispMapCacheLocatorRlocDecapPackets,
       "lispMapCacheLocatorRlocEncapOctets": lispMapCacheLocatorRlocEncapOctets,
       "lispMapCacheLocatorRlocEncapPackets": lispMapCacheLocatorRlocEncapPackets,
       "lispConfiguredLocatorTable": lispConfiguredLocatorTable,
       "lispConfiguredLocatorEntry": lispConfiguredLocatorEntry,
       "lispConfiguredLocatorRlocLength": lispConfiguredLocatorRlocLength,
       "lispConfiguredLocatorRloc": lispConfiguredLocatorRloc,
       "lispConfiguredLocatorRlocState": lispConfiguredLocatorRlocState,
       "lispConfiguredLocatorRlocLocal": lispConfiguredLocatorRlocLocal,
       "lispConfiguredLocatorRlocTimeStamp": lispConfiguredLocatorRlocTimeStamp,
       "lispConfiguredLocatorRlocDecapOctets": lispConfiguredLocatorRlocDecapOctets,
       "lispConfiguredLocatorRlocDecapPackets": lispConfiguredLocatorRlocDecapPackets,
       "lispConfiguredLocatorRlocEncapOctets": lispConfiguredLocatorRlocEncapOctets,
       "lispConfiguredLocatorRlocEncapPackets": lispConfiguredLocatorRlocEncapPackets,
       "lispEidRegistrationTable": lispEidRegistrationTable,
       "lispEidRegistrationEntry": lispEidRegistrationEntry,
       "lispEidRegistrationEidLength": lispEidRegistrationEidLength,
       "lispEidRegistrationEid": lispEidRegistrationEid,
       "lispEidRegistrationSiteName": lispEidRegistrationSiteName,
       "lispEidRegistrationSiteDescription": lispEidRegistrationSiteDescription,
       "lispEidRegistrationIsRegistered": lispEidRegistrationIsRegistered,
       "lispEidRegistrationFirstTimeStamp": lispEidRegistrationFirstTimeStamp,
       "lispEidRegistrationLastTimeStamp": lispEidRegistrationLastTimeStamp,
       "lispEidRegistrationLastRegisterSenderLength": lispEidRegistrationLastRegisterSenderLength,
       "lispEidRegistrationLastRegisterSender": lispEidRegistrationLastRegisterSender,
       "lispEidRegistrationAuthenticationErrors": lispEidRegistrationAuthenticationErrors,
       "lispEidRegistrationRlocsMismatch": lispEidRegistrationRlocsMismatch,
       "lispEidRegistrationEtrTable": lispEidRegistrationEtrTable,
       "lispEidRegistrationEtrEntry": lispEidRegistrationEtrEntry,
       "lispEidRegistrationEtrSenderLength": lispEidRegistrationEtrSenderLength,
       "lispEidRegistrationEtrSender": lispEidRegistrationEtrSender,
       "lispEidRegistrationEtrLastTimeStamp": lispEidRegistrationEtrLastTimeStamp,
       "lispEidRegistrationEtrTtl": lispEidRegistrationEtrTtl,
       "lispEidRegistrationEtrProxyReply": lispEidRegistrationEtrProxyReply,
       "lispEidRegistrationEtrWantsMapNotify": lispEidRegistrationEtrWantsMapNotify,
       "lispEidRegistrationLocatorTable": lispEidRegistrationLocatorTable,
       "lispEidRegistrationLocatorEntry": lispEidRegistrationLocatorEntry,
       "lispEidRegistrationLocatorRlocLength": lispEidRegistrationLocatorRlocLength,
       "lispEidRegistrationLocatorRloc": lispEidRegistrationLocatorRloc,
       "lispEidRegistrationLocatorRlocState": lispEidRegistrationLocatorRlocState,
       "lispEidRegistrationLocatorIsLocal": lispEidRegistrationLocatorIsLocal,
       "lispEidRegistrationLocatorPriority": lispEidRegistrationLocatorPriority,
       "lispEidRegistrationLocatorWeight": lispEidRegistrationLocatorWeight,
       "lispEidRegistrationLocatorMPriority": lispEidRegistrationLocatorMPriority,
       "lispEidRegistrationLocatorMWeight": lispEidRegistrationLocatorMWeight,
       "lispUseMapServerTable": lispUseMapServerTable,
       "lispUseMapServerEntry": lispUseMapServerEntry,
       "lispUseMapServerAddressLength": lispUseMapServerAddressLength,
       "lispUseMapServerAddress": lispUseMapServerAddress,
       "lispUseMapServerState": lispUseMapServerState,
       "lispUseMapResolverTable": lispUseMapResolverTable,
       "lispUseMapResolverEntry": lispUseMapResolverEntry,
       "lispUseMapResolverAddressLength": lispUseMapResolverAddressLength,
       "lispUseMapResolverAddress": lispUseMapResolverAddress,
       "lispUseMapResolverState": lispUseMapResolverState,
       "lispUseProxyEtrTable": lispUseProxyEtrTable,
       "lispUseProxyEtrEntry": lispUseProxyEtrEntry,
       "lispUseProxyEtrAddressLength": lispUseProxyEtrAddressLength,
       "lispUseProxyEtrAddress": lispUseProxyEtrAddress,
       "lispUseProxyEtrPriority": lispUseProxyEtrPriority,
       "lispUseProxyEtrWeight": lispUseProxyEtrWeight,
       "lispUseProxyEtrMPriority": lispUseProxyEtrMPriority,
       "lispUseProxyEtrMWeight": lispUseProxyEtrMWeight,
       "lispUseProxyEtrState": lispUseProxyEtrState,
       "lispConformance": lispConformance,
       "lispCompliances": lispCompliances,
       "lispMIBComplianceEtr": lispMIBComplianceEtr,
       "lispMIBComplianceItr": lispMIBComplianceItr,
       "lispMIBCompliancePetr": lispMIBCompliancePetr,
       "lispMIBCompliancePitr": lispMIBCompliancePitr,
       "lispMIBComplianceMapServer": lispMIBComplianceMapServer,
       "lispMIBComplianceMapResolver": lispMIBComplianceMapResolver,
       "lispGroups": lispGroups,
       "lispMIBEtrGroup": lispMIBEtrGroup,
       "lispMIBItrGroup": lispMIBItrGroup,
       "lispMIBPetrGroup": lispMIBPetrGroup,
       "lispMIBPitrGroup": lispMIBPitrGroup,
       "lispMIBMapServerGroup": lispMIBMapServerGroup,
       "lispMIBMapResolverGroup": lispMIBMapResolverGroup,
       "lispMIBEtrExtendedGroup": lispMIBEtrExtendedGroup,
       "lispMIBItrExtendedGroup": lispMIBItrExtendedGroup,
       "lispMIBMapServerExtendedGroup": lispMIBMapServerExtendedGroup,
       "lispMIBTuningParametersGroup": lispMIBTuningParametersGroup,
       "lispMIBEncapStatisticsGroup": lispMIBEncapStatisticsGroup,
       "lispMIBDecapStatisticsGroup": lispMIBDecapStatisticsGroup,
       "lispMIBDiagnosticsGroup": lispMIBDiagnosticsGroup,
       "lispMIBVrfGroup": lispMIBVrfGroup}
)
