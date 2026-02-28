# SNMP MIB module (CISCO-IETF-IP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-IP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:32:29 2026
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

(InterfaceIndex,
 InterfaceIndexOrZero,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "InterfaceIndexOrZero",
    "ifIndex")

(InetAddress,
 InetAddressPrefixLength,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressPrefixLength",
    "InetAddressType")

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
 RowPointer,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowPointer",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoIetfIpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 86)
)
if mibBuilder.loadTexts:
    ciscoIetfIpMIB.setRevisions(
        ("2002-03-04 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoIetfIpMIB.setLastUpdated("200203040000Z")
if mibBuilder.loadTexts:
    ciscoIetfIpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIetfIpMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Phone: +1 800 553-NETS Email: cs-ipv6@cisco.com")
if mibBuilder.loadTexts:
    ciscoIetfIpMIB.setDescription("The MIB module for managing IP and ICMP implementations, but excluding the management of IP routes.")


# Types definitions


# TEXTUAL-CONVENTIONS



class Ipv6AddrIfIdentifier(TextualConvention, OctetString):
    status = "current"
    displayHint = "2x:"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 8),
    )

    if mibBuilder.loadTexts:
        description = "This data type is used to model IPv6 address interface identifiers. This is a binary string of up to 8 octets in network byte-order."


class ScopeId(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "A Scope Identifier identifies an instance of a specific scope. The scope identifier MUST disambiguate identical address values. For link-local addresses, the scope identifier will typically be the interface index (ifIndex as defined in the IF-MIB) of the interface on which the address is configured. The scope identifier may contain the special value 0 which refers to the default scope. The default scope may be used in cases where the valid scope identifier is not known (e.g., a management application needs to write a site-local InetAddressIPv6 address without knowing the site identifier value). The default scope SHOULD NOT be used as an easy way out in cases where the scope identifier for a non-global IPv6 address is known."


# MIB Managed Objects in the order of their OIDs

_CiscoIetfIpMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIetfIpMIBObjects = _CiscoIetfIpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1)
)
_CIp_ObjectIdentity = ObjectIdentity
cIp = _CIp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1)
)
_CIpAddressPfxTable_Object = MibTable
cIpAddressPfxTable = _CIpAddressPfxTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cIpAddressPfxTable.setStatus("current")
if mibBuilder.loadTexts:
    cIpAddressPfxTable.setDescription("Inet prefix table.")
_CIpAddressPfxEntry_Object = MibTableRow
cIpAddressPfxEntry = _CIpAddressPfxEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 1, 1)
)
cIpAddressPfxEntry.setIndexNames(
    (0, "CISCO-IETF-IP-MIB", "cIpAddressPfxIfIndex"),
    (0, "CISCO-IETF-IP-MIB", "cIpAddressPfxType"),
    (0, "CISCO-IETF-IP-MIB", "cIpAddressPfxPfx"),
    (0, "CISCO-IETF-IP-MIB", "cIpAddressPfxLength"),
)
if mibBuilder.loadTexts:
    cIpAddressPfxEntry.setStatus("current")
if mibBuilder.loadTexts:
    cIpAddressPfxEntry.setDescription("Inet prefix entry.")
_CIpAddressPfxIfIndex_Type = InterfaceIndex
_CIpAddressPfxIfIndex_Object = MibTableColumn
cIpAddressPfxIfIndex = _CIpAddressPfxIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 1, 1, 1),
    _CIpAddressPfxIfIndex_Type()
)
cIpAddressPfxIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpAddressPfxIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cIpAddressPfxIfIndex.setDescription("The interface on which this prefix is configured.")
_CIpAddressPfxType_Type = InetAddressType
_CIpAddressPfxType_Object = MibTableColumn
cIpAddressPfxType = _CIpAddressPfxType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 1, 1, 2),
    _CIpAddressPfxType_Type()
)
cIpAddressPfxType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpAddressPfxType.setStatus("current")
if mibBuilder.loadTexts:
    cIpAddressPfxType.setDescription("The address type of cIpAddressPfxPfx. Only IPv4 and IPv6 addresses are expected.")


class _CIpAddressPfxPfx_Type(InetAddress):
    """Custom type cIpAddressPfxPfx based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 36),
    )


_CIpAddressPfxPfx_Type.__name__ = "InetAddress"
_CIpAddressPfxPfx_Object = MibTableColumn
cIpAddressPfxPfx = _CIpAddressPfxPfx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 1, 1, 3),
    _CIpAddressPfxPfx_Type()
)
cIpAddressPfxPfx.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpAddressPfxPfx.setStatus("current")
if mibBuilder.loadTexts:
    cIpAddressPfxPfx.setDescription("The address prefix. Bits after cIpAddressPfxLength must be zero.")
_CIpAddressPfxLength_Type = InetAddressPrefixLength
_CIpAddressPfxLength_Object = MibTableColumn
cIpAddressPfxLength = _CIpAddressPfxLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 1, 1, 4),
    _CIpAddressPfxLength_Type()
)
cIpAddressPfxLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpAddressPfxLength.setStatus("current")
if mibBuilder.loadTexts:
    cIpAddressPfxLength.setDescription("The prefix length associated with this prefix.")


class _CIpAddressPfxOrigin_Type(Integer32):
    """Custom type cIpAddressPfxOrigin based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("manual", 2),
          ("wellknown", 3),
          ("dhcp", 4),
          ("routeradv", 5))
    )


_CIpAddressPfxOrigin_Type.__name__ = "Integer32"
_CIpAddressPfxOrigin_Object = MibTableColumn
cIpAddressPfxOrigin = _CIpAddressPfxOrigin_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 1, 1, 5),
    _CIpAddressPfxOrigin_Type()
)
cIpAddressPfxOrigin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpAddressPfxOrigin.setStatus("current")
if mibBuilder.loadTexts:
    cIpAddressPfxOrigin.setDescription("The origin of this prefix. manual(2) indicates a prefix that was manually configured. wellknown(3) indicates a well-known prefix, e.g. 169.254/16 for IPv4 autoconfiguration or fe80::/10 for IPv6 link-local addresses. dhcp(4) indicates a prefix that was assigned by a DHCP server. routeradv(5) indicates a prefix learned from a router advertisement.")
_CIpAddressPfxOnLinkFlag_Type = TruthValue
_CIpAddressPfxOnLinkFlag_Object = MibTableColumn
cIpAddressPfxOnLinkFlag = _CIpAddressPfxOnLinkFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 1, 1, 6),
    _CIpAddressPfxOnLinkFlag_Type()
)
cIpAddressPfxOnLinkFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpAddressPfxOnLinkFlag.setStatus("current")
if mibBuilder.loadTexts:
    cIpAddressPfxOnLinkFlag.setDescription("This object has the value 'true(1)', if this prefix can be used for on-link determination and the value 'false(2)' otherwise.")
_CIpAddressPfxAutonomousFlag_Type = TruthValue
_CIpAddressPfxAutonomousFlag_Object = MibTableColumn
cIpAddressPfxAutonomousFlag = _CIpAddressPfxAutonomousFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 1, 1, 7),
    _CIpAddressPfxAutonomousFlag_Type()
)
cIpAddressPfxAutonomousFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpAddressPfxAutonomousFlag.setStatus("current")
if mibBuilder.loadTexts:
    cIpAddressPfxAutonomousFlag.setDescription("Autonomous address configuration flag. When true(1), indicates that this prefix can be used for autonomous address configuration (i.e. can be used to form a local interface address). If false(2), it is not used to autoconfigure a local interface address.")
_CIpAddressPfxAdvPfdLifetime_Type = Unsigned32
_CIpAddressPfxAdvPfdLifetime_Object = MibTableColumn
cIpAddressPfxAdvPfdLifetime = _CIpAddressPfxAdvPfdLifetime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 1, 1, 8),
    _CIpAddressPfxAdvPfdLifetime_Type()
)
cIpAddressPfxAdvPfdLifetime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpAddressPfxAdvPfdLifetime.setStatus("current")
if mibBuilder.loadTexts:
    cIpAddressPfxAdvPfdLifetime.setUnits("seconds")
if mibBuilder.loadTexts:
    cIpAddressPfxAdvPfdLifetime.setDescription("The length of time in seconds that this prefix will remain preferred, i.e. time until deprecation. A value of 4,294,967,295 represents infinity. The address generated from a deprecated prefix should no longer be used as a source address in new communications, but packets received on such an interface are processed as expected.")
_CIpAddressPfxAdvValidLifetime_Type = Unsigned32
_CIpAddressPfxAdvValidLifetime_Object = MibTableColumn
cIpAddressPfxAdvValidLifetime = _CIpAddressPfxAdvValidLifetime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 1, 1, 9),
    _CIpAddressPfxAdvValidLifetime_Type()
)
cIpAddressPfxAdvValidLifetime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpAddressPfxAdvValidLifetime.setStatus("current")
if mibBuilder.loadTexts:
    cIpAddressPfxAdvValidLifetime.setUnits("seconds")
if mibBuilder.loadTexts:
    cIpAddressPfxAdvValidLifetime.setDescription("The length of time in seconds that this prefix will remain valid, i.e. time until invalidation. A value of 4,294,967,295 represents infinity. The address generated from an invalidated prefix should not appear as the destination or source address of a packet.")
_CIpAddressTable_Object = MibTable
cIpAddressTable = _CIpAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cIpAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    cIpAddressTable.setDescription("Inet address table.")
_CIpAddressEntry_Object = MibTableRow
cIpAddressEntry = _CIpAddressEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 2, 1)
)
cIpAddressEntry.setIndexNames(
    (0, "CISCO-IETF-IP-MIB", "cIpAddressAddrType"),
    (0, "CISCO-IETF-IP-MIB", "cIpAddressAddr"),
)
if mibBuilder.loadTexts:
    cIpAddressEntry.setStatus("current")
if mibBuilder.loadTexts:
    cIpAddressEntry.setDescription("Inet addr entry.")
_CIpAddressAddrType_Type = InetAddressType
_CIpAddressAddrType_Object = MibTableColumn
cIpAddressAddrType = _CIpAddressAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 2, 1, 1),
    _CIpAddressAddrType_Type()
)
cIpAddressAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpAddressAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cIpAddressAddrType.setDescription("The address type of cIpAddressAddr.")


class _CIpAddressAddr_Type(InetAddress):
    """Custom type cIpAddressAddr based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 36),
    )


_CIpAddressAddr_Type.__name__ = "InetAddress"
_CIpAddressAddr_Object = MibTableColumn
cIpAddressAddr = _CIpAddressAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 2, 1, 2),
    _CIpAddressAddr_Type()
)
cIpAddressAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpAddressAddr.setStatus("current")
if mibBuilder.loadTexts:
    cIpAddressAddr.setDescription("The IP address to which this entry's addressing information pertains.")
_CIpAddressIfIndex_Type = InterfaceIndex
_CIpAddressIfIndex_Object = MibTableColumn
cIpAddressIfIndex = _CIpAddressIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 2, 1, 3),
    _CIpAddressIfIndex_Type()
)
cIpAddressIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpAddressIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cIpAddressIfIndex.setDescription("The index value which uniquely identifies the interface to which this entry is applicable. The interface identified by a particular value of this index is the same interface as identified by the same value of the IF-MIB's ifIndex.")


class _CIpAddressType_Type(Integer32):
    """Custom type cIpAddressType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unicast", 1),
          ("anycast", 2),
          ("broadcast", 3))
    )


_CIpAddressType_Type.__name__ = "Integer32"
_CIpAddressType_Object = MibTableColumn
cIpAddressType = _CIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 2, 1, 4),
    _CIpAddressType_Type()
)
cIpAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cIpAddressType.setDescription("The type of address. broadcast(3) is not a valid value for IPv6 addresses.")
_CIpAddressPrefix_Type = RowPointer
_CIpAddressPrefix_Object = MibTableColumn
cIpAddressPrefix = _CIpAddressPrefix_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 2, 1, 5),
    _CIpAddressPrefix_Type()
)
cIpAddressPrefix.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpAddressPrefix.setStatus("current")
if mibBuilder.loadTexts:
    cIpAddressPrefix.setDescription("A pointer to the row in the prefix table to which this address belongs. May be { 0 0 } if there is no such row.")


class _CIpAddressOrigin_Type(Integer32):
    """Custom type cIpAddressOrigin based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("manual", 2),
          ("wellknown", 3),
          ("dhcp", 4),
          ("linklayer", 5),
          ("random", 6))
    )


_CIpAddressOrigin_Type.__name__ = "Integer32"
_CIpAddressOrigin_Object = MibTableColumn
cIpAddressOrigin = _CIpAddressOrigin_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 2, 1, 6),
    _CIpAddressOrigin_Type()
)
cIpAddressOrigin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpAddressOrigin.setStatus("current")
if mibBuilder.loadTexts:
    cIpAddressOrigin.setDescription("The origin of the address. manual(2) indicates that the address was manually configured. wellknown(3) indicates an address constructed from a well-known value, e.g. an IANA-assigned anycast address. dhcp(4) indicates an address that was assigned to this system by a DHCP server. linklayer(5) indicates an address created by IPv6 stateless autoconfiguration. random(6) indicates an address chosen by random, e.g. an IPv4 address within 169.254/16, or an RFC 3041 privacy address.")


class _CIpAddressStatus_Type(Integer32):
    """Custom type cIpAddressStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("preferred", 1),
          ("deprecated", 2),
          ("invalid", 3),
          ("inaccessible", 4),
          ("unknown", 5),
          ("tentative", 6),
          ("duplicate", 7))
    )


_CIpAddressStatus_Type.__name__ = "Integer32"
_CIpAddressStatus_Object = MibTableColumn
cIpAddressStatus = _CIpAddressStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 2, 1, 7),
    _CIpAddressStatus_Type()
)
cIpAddressStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpAddressStatus.setStatus("current")
if mibBuilder.loadTexts:
    cIpAddressStatus.setDescription("Address status. The preferred(1) state indicates that this is a valid address that can appear as the destination or source address of a packet. The deprecated(2) state indicates that this is a valid but deprecated address that should no longer be used as a source address in new communications, but packets addressed to such an address are processed as expected. The invalid(3) state indicates that this is not valid address which should not appear as the destination or source address of a packet. The inaccessible(4) state indicates that the address is not accessible because the interface to which this address is assigned is not operational. The tentative(6) state indicates the uniqueness of the address on the link is being verified. The duplicate(7) state indicates the address has been determined to be non-unique on the link and so must not be used. In the absence of other information, an IPv4 address is always preferred(1).")
_CInetNetToMediaTable_Object = MibTable
cInetNetToMediaTable = _CInetNetToMediaTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cInetNetToMediaTable.setStatus("current")
if mibBuilder.loadTexts:
    cInetNetToMediaTable.setDescription("The IP Address Translation table used for mapping from IP addresses to physical addresses. The Address Translation tables contain the IP address to 'physical' address equivalences. Some interfaces do not use translation tables for determining address equivalences (e.g., DDN-X.25 has an algorithmic method); if all interfaces are of this type, then the Address Translation table is empty, i.e., has zero entries.")
_CInetNetToMediaEntry_Object = MibTableRow
cInetNetToMediaEntry = _CInetNetToMediaEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 3, 1)
)
cInetNetToMediaEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IETF-IP-MIB", "cInetNetToMediaNetAddressType"),
    (0, "CISCO-IETF-IP-MIB", "cInetNetToMediaNetAddress"),
)
if mibBuilder.loadTexts:
    cInetNetToMediaEntry.setStatus("current")
if mibBuilder.loadTexts:
    cInetNetToMediaEntry.setDescription("Each entry contains one IP address to `physical' address equivalence.")
_CInetNetToMediaNetAddressType_Type = InetAddressType
_CInetNetToMediaNetAddressType_Object = MibTableColumn
cInetNetToMediaNetAddressType = _CInetNetToMediaNetAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 3, 1, 1),
    _CInetNetToMediaNetAddressType_Type()
)
cInetNetToMediaNetAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cInetNetToMediaNetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cInetNetToMediaNetAddressType.setDescription("The type of cInetNetToMediaNetAddress.")


class _CInetNetToMediaNetAddress_Type(InetAddress):
    """Custom type cInetNetToMediaNetAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 36),
    )


_CInetNetToMediaNetAddress_Type.__name__ = "InetAddress"
_CInetNetToMediaNetAddress_Object = MibTableColumn
cInetNetToMediaNetAddress = _CInetNetToMediaNetAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 3, 1, 2),
    _CInetNetToMediaNetAddress_Type()
)
cInetNetToMediaNetAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cInetNetToMediaNetAddress.setStatus("current")
if mibBuilder.loadTexts:
    cInetNetToMediaNetAddress.setDescription("The IP Address corresponding to the media-dependent `physical' address.")
_CInetNetToMediaPhysAddress_Type = PhysAddress
_CInetNetToMediaPhysAddress_Object = MibTableColumn
cInetNetToMediaPhysAddress = _CInetNetToMediaPhysAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 3, 1, 3),
    _CInetNetToMediaPhysAddress_Type()
)
cInetNetToMediaPhysAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cInetNetToMediaPhysAddress.setStatus("current")
if mibBuilder.loadTexts:
    cInetNetToMediaPhysAddress.setDescription("The media-dependent `physical' address.")
_CInetNetToMediaLastUpdated_Type = TimeStamp
_CInetNetToMediaLastUpdated_Object = MibTableColumn
cInetNetToMediaLastUpdated = _CInetNetToMediaLastUpdated_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 3, 1, 4),
    _CInetNetToMediaLastUpdated_Type()
)
cInetNetToMediaLastUpdated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cInetNetToMediaLastUpdated.setStatus("current")
if mibBuilder.loadTexts:
    cInetNetToMediaLastUpdated.setDescription("The value of sysUpTime at the time this entry was last updated. If this entry was updated prior to the last re- initialization of the local network management subsystem, then this object contains a zero value.")


class _CInetNetToMediaType_Type(Integer32):
    """Custom type cInetNetToMediaType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("invalid", 2),
          ("dynamic", 3),
          ("static", 4),
          ("local", 5))
    )


_CInetNetToMediaType_Type.__name__ = "Integer32"
_CInetNetToMediaType_Object = MibTableColumn
cInetNetToMediaType = _CInetNetToMediaType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 3, 1, 5),
    _CInetNetToMediaType_Type()
)
cInetNetToMediaType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cInetNetToMediaType.setStatus("current")
if mibBuilder.loadTexts:
    cInetNetToMediaType.setDescription("The type of mapping. Setting this object to the value invalid(2) has the effect of invalidating the corresponding entry in the cInetNetToMediaTable. That is, it effectively disassociates the interface identified with said entry from the mapping identified with said entry. It is an implementation-specific matter as to whether the agent removes an invalidated entry from the table. Accordingly, management stations must be prepared to receive tabular information from agents that corresponds to entries not currently in use. Proper interpretation of such entries requires examination of the relevant cInetNetToMediaType object. The 'dynamic(3)' type indicates that the IP address to physical addresses mapping has been dynamically resolved using e.g. IPv4 ARP or the IPv6 Neighbor Discovery protocol. The 'static(4)' type indicates that the mapping has been statically configured. The 'local(5)' type indicates that the mapping is provided for an entity's own interface address.")


class _CInetNetToMediaState_Type(Integer32):
    """Custom type cInetNetToMediaState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("reachable", 1),
          ("stale", 2),
          ("delay", 3),
          ("probe", 4),
          ("invalid", 5),
          ("unknown", 6),
          ("incomplete", 7))
    )


_CInetNetToMediaState_Type.__name__ = "Integer32"
_CInetNetToMediaState_Object = MibTableColumn
cInetNetToMediaState = _CInetNetToMediaState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 3, 1, 6),
    _CInetNetToMediaState_Type()
)
cInetNetToMediaState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cInetNetToMediaState.setStatus("current")
if mibBuilder.loadTexts:
    cInetNetToMediaState.setReference("RFC2461")
if mibBuilder.loadTexts:
    cInetNetToMediaState.setDescription("The Neighbor Unreachability Detection [3] state for the interface when the address mapping in this entry is used. If Neighbor Unreachability Detection is not in use (e.g. for IPv4), this object is always unknown(6).")
_CIpv6ScopeIdTable_Object = MibTable
cIpv6ScopeIdTable = _CIpv6ScopeIdTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cIpv6ScopeIdTable.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6ScopeIdTable.setDescription("The table used to describe IPv6 unicast and multicast scope zones.")
_CIpv6ScopeIdEntry_Object = MibTableRow
cIpv6ScopeIdEntry = _CIpv6ScopeIdEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 4, 1)
)
cIpv6ScopeIdEntry.setIndexNames(
    (0, "CISCO-IETF-IP-MIB", "cIpv6ScopeIdIfIndex"),
)
if mibBuilder.loadTexts:
    cIpv6ScopeIdEntry.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6ScopeIdEntry.setDescription("Each entry contains the list of scope identifiers on a given interface.")
_CIpv6ScopeIdIfIndex_Type = InterfaceIndex
_CIpv6ScopeIdIfIndex_Object = MibTableColumn
cIpv6ScopeIdIfIndex = _CIpv6ScopeIdIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 4, 1, 1),
    _CIpv6ScopeIdIfIndex_Type()
)
cIpv6ScopeIdIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpv6ScopeIdIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6ScopeIdIfIndex.setDescription("The interface to which these scopes belong.")
_CIpv6ScopeIdLinkLocal_Type = ScopeId
_CIpv6ScopeIdLinkLocal_Object = MibTableColumn
cIpv6ScopeIdLinkLocal = _CIpv6ScopeIdLinkLocal_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 4, 1, 2),
    _CIpv6ScopeIdLinkLocal_Type()
)
cIpv6ScopeIdLinkLocal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpv6ScopeIdLinkLocal.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6ScopeIdLinkLocal.setDescription("The Scope Identifier for the link-local scope on this interface.")
_CIpv6ScopeIdSubnetLocal_Type = ScopeId
_CIpv6ScopeIdSubnetLocal_Object = MibTableColumn
cIpv6ScopeIdSubnetLocal = _CIpv6ScopeIdSubnetLocal_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 4, 1, 3),
    _CIpv6ScopeIdSubnetLocal_Type()
)
cIpv6ScopeIdSubnetLocal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpv6ScopeIdSubnetLocal.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6ScopeIdSubnetLocal.setDescription("The Scope Identifier for the subnet-local scope on this interface.")
_CIpv6ScopeIdAdminLocal_Type = ScopeId
_CIpv6ScopeIdAdminLocal_Object = MibTableColumn
cIpv6ScopeIdAdminLocal = _CIpv6ScopeIdAdminLocal_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 4, 1, 4),
    _CIpv6ScopeIdAdminLocal_Type()
)
cIpv6ScopeIdAdminLocal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpv6ScopeIdAdminLocal.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6ScopeIdAdminLocal.setDescription("The Scope Identifier for the admin-local scope on this interface.")
_CIpv6ScopeIdSiteLocal_Type = ScopeId
_CIpv6ScopeIdSiteLocal_Object = MibTableColumn
cIpv6ScopeIdSiteLocal = _CIpv6ScopeIdSiteLocal_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 4, 1, 5),
    _CIpv6ScopeIdSiteLocal_Type()
)
cIpv6ScopeIdSiteLocal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpv6ScopeIdSiteLocal.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6ScopeIdSiteLocal.setDescription("The Scope Identifier for the site-local scope on this interface.")
_CIpv6ScopeId6_Type = ScopeId
_CIpv6ScopeId6_Object = MibTableColumn
cIpv6ScopeId6 = _CIpv6ScopeId6_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 4, 1, 6),
    _CIpv6ScopeId6_Type()
)
cIpv6ScopeId6.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpv6ScopeId6.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6ScopeId6.setDescription("The Scope Identifier for scope 6 on this interface.")
_CIpv6ScopeId7_Type = ScopeId
_CIpv6ScopeId7_Object = MibTableColumn
cIpv6ScopeId7 = _CIpv6ScopeId7_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 4, 1, 7),
    _CIpv6ScopeId7_Type()
)
cIpv6ScopeId7.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpv6ScopeId7.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6ScopeId7.setDescription("The Scope Identifier for scope 7 on this interface.")
_CIpv6ScopeIdOrganizationLocal_Type = ScopeId
_CIpv6ScopeIdOrganizationLocal_Object = MibTableColumn
cIpv6ScopeIdOrganizationLocal = _CIpv6ScopeIdOrganizationLocal_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 4, 1, 8),
    _CIpv6ScopeIdOrganizationLocal_Type()
)
cIpv6ScopeIdOrganizationLocal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpv6ScopeIdOrganizationLocal.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6ScopeIdOrganizationLocal.setDescription("The Scope Identifier for the orgainzation-local scope on this interface.")
_CIpv6ScopeId9_Type = ScopeId
_CIpv6ScopeId9_Object = MibTableColumn
cIpv6ScopeId9 = _CIpv6ScopeId9_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 4, 1, 9),
    _CIpv6ScopeId9_Type()
)
cIpv6ScopeId9.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpv6ScopeId9.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6ScopeId9.setDescription("The Scope Identifier for scope 9 on this interface.")
_CIpv6ScopeIdA_Type = ScopeId
_CIpv6ScopeIdA_Object = MibTableColumn
cIpv6ScopeIdA = _CIpv6ScopeIdA_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 4, 1, 10),
    _CIpv6ScopeIdA_Type()
)
cIpv6ScopeIdA.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpv6ScopeIdA.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6ScopeIdA.setDescription("The Scope Identifier for scope A on this interface.")
_CIpv6ScopeIdB_Type = ScopeId
_CIpv6ScopeIdB_Object = MibTableColumn
cIpv6ScopeIdB = _CIpv6ScopeIdB_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 4, 1, 11),
    _CIpv6ScopeIdB_Type()
)
cIpv6ScopeIdB.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpv6ScopeIdB.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6ScopeIdB.setDescription("The Scope Identifier for scope B on this interface.")
_CIpv6ScopeIdC_Type = ScopeId
_CIpv6ScopeIdC_Object = MibTableColumn
cIpv6ScopeIdC = _CIpv6ScopeIdC_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 4, 1, 12),
    _CIpv6ScopeIdC_Type()
)
cIpv6ScopeIdC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpv6ScopeIdC.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6ScopeIdC.setDescription("The Scope Identifier for scope C on this interface.")
_CIpv6ScopeIdD_Type = ScopeId
_CIpv6ScopeIdD_Object = MibTableColumn
cIpv6ScopeIdD = _CIpv6ScopeIdD_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 1, 4, 1, 13),
    _CIpv6ScopeIdD_Type()
)
cIpv6ScopeIdD.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpv6ScopeIdD.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6ScopeIdD.setDescription("The Scope Identifier for scope D on this interface.")
_CIpv6_ObjectIdentity = ObjectIdentity
cIpv6 = _CIpv6_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 2)
)


class _CIpv6Forwarding_Type(Integer32):
    """Custom type cIpv6Forwarding based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("forwarding", 1),
          ("notForwarding", 2))
    )


_CIpv6Forwarding_Type.__name__ = "Integer32"
_CIpv6Forwarding_Object = MibScalar
cIpv6Forwarding = _CIpv6Forwarding_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 2, 1),
    _CIpv6Forwarding_Type()
)
cIpv6Forwarding.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIpv6Forwarding.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6Forwarding.setDescription("The indication of whether this entity is acting as an IPv6 router in respect to the forwarding of datagrams received by, but not addressed to, this entity. IPv6 routers forward datagrams. IPv6 hosts do not (except those source-routed via the host).")


class _CIpv6DefaultHopLimit_Type(Integer32):
    """Custom type cIpv6DefaultHopLimit based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CIpv6DefaultHopLimit_Type.__name__ = "Integer32"
_CIpv6DefaultHopLimit_Object = MibScalar
cIpv6DefaultHopLimit = _CIpv6DefaultHopLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 2, 2),
    _CIpv6DefaultHopLimit_Type()
)
cIpv6DefaultHopLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIpv6DefaultHopLimit.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6DefaultHopLimit.setDescription("The default value inserted into the Hop Limit field of the IPv6 header of datagrams originated at this entity, whenever a Hop Limit value is not supplied by the transport layer protocol.")
_CIpv6InterfaceTable_Object = MibTable
cIpv6InterfaceTable = _CIpv6InterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cIpv6InterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6InterfaceTable.setDescription("The table containing per-interface IPv6-specific information.")
_CIpv6InterfaceEntry_Object = MibTableRow
cIpv6InterfaceEntry = _CIpv6InterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 2, 3, 1)
)
cIpv6InterfaceEntry.setIndexNames(
    (0, "CISCO-IETF-IP-MIB", "cIpv6InterfaceIfIndex"),
)
if mibBuilder.loadTexts:
    cIpv6InterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6InterfaceEntry.setDescription("An entry containing IPv6-specific information for a given interface.")
_CIpv6InterfaceIfIndex_Type = InterfaceIndex
_CIpv6InterfaceIfIndex_Object = MibTableColumn
cIpv6InterfaceIfIndex = _CIpv6InterfaceIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 2, 3, 1, 1),
    _CIpv6InterfaceIfIndex_Type()
)
cIpv6InterfaceIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpv6InterfaceIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6InterfaceIfIndex.setDescription("The interface for which this row contains IPv6-specific information.")
_CIpv6InterfaceEffectiveMtu_Type = Unsigned32
_CIpv6InterfaceEffectiveMtu_Object = MibTableColumn
cIpv6InterfaceEffectiveMtu = _CIpv6InterfaceEffectiveMtu_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 2, 3, 1, 2),
    _CIpv6InterfaceEffectiveMtu_Type()
)
cIpv6InterfaceEffectiveMtu.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpv6InterfaceEffectiveMtu.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6InterfaceEffectiveMtu.setUnits("octets")
if mibBuilder.loadTexts:
    cIpv6InterfaceEffectiveMtu.setDescription("The size of the largest IPv6 packet which can be sent/received on the interface, specified in octets.")


class _CIpv6InterfaceReasmMaxSize_Type(Unsigned32):
    """Custom type cIpv6InterfaceReasmMaxSize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CIpv6InterfaceReasmMaxSize_Type.__name__ = "Unsigned32"
_CIpv6InterfaceReasmMaxSize_Object = MibTableColumn
cIpv6InterfaceReasmMaxSize = _CIpv6InterfaceReasmMaxSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 2, 3, 1, 3),
    _CIpv6InterfaceReasmMaxSize_Type()
)
cIpv6InterfaceReasmMaxSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpv6InterfaceReasmMaxSize.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6InterfaceReasmMaxSize.setUnits("octets")
if mibBuilder.loadTexts:
    cIpv6InterfaceReasmMaxSize.setDescription("The size of the largest IPv6 datagram which this entity can re-assemble from incoming IPv6 fragmented datagrams received on this interface.")
_CIpv6InterfaceIdentifier_Type = Ipv6AddrIfIdentifier
_CIpv6InterfaceIdentifier_Object = MibTableColumn
cIpv6InterfaceIdentifier = _CIpv6InterfaceIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 2, 3, 1, 4),
    _CIpv6InterfaceIdentifier_Type()
)
cIpv6InterfaceIdentifier.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIpv6InterfaceIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6InterfaceIdentifier.setDescription("The Interface Identifier for this interface that is (at least) unique on the link this interface is attached to. The Interface Identifier is combined with an address prefix to form an interface address. By default, the Interface Identifier is autoconfigured according to the rules of the link type this interface is attached to.")


class _CIpv6InterfaceIdentifierLength_Type(Integer32):
    """Custom type cIpv6InterfaceIdentifierLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 64),
    )


_CIpv6InterfaceIdentifierLength_Type.__name__ = "Integer32"
_CIpv6InterfaceIdentifierLength_Object = MibTableColumn
cIpv6InterfaceIdentifierLength = _CIpv6InterfaceIdentifierLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 2, 3, 1, 5),
    _CIpv6InterfaceIdentifierLength_Type()
)
cIpv6InterfaceIdentifierLength.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIpv6InterfaceIdentifierLength.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6InterfaceIdentifierLength.setUnits("bits")
if mibBuilder.loadTexts:
    cIpv6InterfaceIdentifierLength.setDescription("The length of the Interface Identifier in bits.")
_CIpv6InterfacePhysicalAddress_Type = PhysAddress
_CIpv6InterfacePhysicalAddress_Object = MibTableColumn
cIpv6InterfacePhysicalAddress = _CIpv6InterfacePhysicalAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 2, 3, 1, 6),
    _CIpv6InterfacePhysicalAddress_Type()
)
cIpv6InterfacePhysicalAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpv6InterfacePhysicalAddress.setStatus("current")
if mibBuilder.loadTexts:
    cIpv6InterfacePhysicalAddress.setDescription("The interface's physical address. For example, for an IPv6 interface attached to an 802.x link, this object normally contains a MAC address. Note that in some cases this address may differ from the address of the interface's protocol sub-layer. The interface's media-specific MIB must define the bit and byte ordering and the format of the value of this object. For interfaces which do not have such an address (e.g., a serial line), this object should contain an octet string of zero length.")
_CIcmp_ObjectIdentity = ObjectIdentity
cIcmp = _CIcmp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 3)
)
_CInetIcmpTable_Object = MibTable
cInetIcmpTable = _CInetIcmpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cInetIcmpTable.setStatus("current")
if mibBuilder.loadTexts:
    cInetIcmpTable.setDescription("The table of generic ICMP counters. These counters may be kept per-interface and/or system-wide.")
_CInetIcmpEntry_Object = MibTableRow
cInetIcmpEntry = _CInetIcmpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 3, 1, 1)
)
cInetIcmpEntry.setIndexNames(
    (0, "CISCO-IETF-IP-MIB", "cInetIcmpAFType"),
    (0, "CISCO-IETF-IP-MIB", "cInetIcmpIfIndex"),
)
if mibBuilder.loadTexts:
    cInetIcmpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cInetIcmpEntry.setDescription("A conceptual row in the inetIcmpTable. A row with an inetIcmpIfIndex value of zero indicates a system-wide value; a row with a non-zero inetIcmpIfIndex indicates an interface-specific value. A system may provide both system-wide and interface-specific values, in which case it is important to note that the system-wide value may not be equal to the sum of the interface-specific value across all interfaces due to e.g. dynamic interface creation/deletion.")
_CInetIcmpAFType_Type = InetAddressType
_CInetIcmpAFType_Object = MibTableColumn
cInetIcmpAFType = _CInetIcmpAFType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 3, 1, 1, 1),
    _CInetIcmpAFType_Type()
)
cInetIcmpAFType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cInetIcmpAFType.setStatus("current")
if mibBuilder.loadTexts:
    cInetIcmpAFType.setDescription("The IP address family of the statistics.")
_CInetIcmpIfIndex_Type = InterfaceIndexOrZero
_CInetIcmpIfIndex_Object = MibTableColumn
cInetIcmpIfIndex = _CInetIcmpIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 3, 1, 1, 2),
    _CInetIcmpIfIndex_Type()
)
cInetIcmpIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cInetIcmpIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cInetIcmpIfIndex.setDescription("The ifindex of the interface, or zero for system-wide stats.")
_CInetIcmpInMsgs_Type = Counter32
_CInetIcmpInMsgs_Object = MibTableColumn
cInetIcmpInMsgs = _CInetIcmpInMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 3, 1, 1, 3),
    _CInetIcmpInMsgs_Type()
)
cInetIcmpInMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cInetIcmpInMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cInetIcmpInMsgs.setDescription("The total number of ICMP messages which the entity received. Note that this counter includes all those counted by cInetIcmpInErrors.")
_CInetIcmpInErrors_Type = Counter32
_CInetIcmpInErrors_Object = MibTableColumn
cInetIcmpInErrors = _CInetIcmpInErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 3, 1, 1, 4),
    _CInetIcmpInErrors_Type()
)
cInetIcmpInErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cInetIcmpInErrors.setStatus("current")
if mibBuilder.loadTexts:
    cInetIcmpInErrors.setDescription("The number of ICMP messages which the entity received but determined as having ICMP-specific errors (bad ICMP checksums, bad length, etc.).")
_CInetIcmpOutMsgs_Type = Counter32
_CInetIcmpOutMsgs_Object = MibTableColumn
cInetIcmpOutMsgs = _CInetIcmpOutMsgs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 3, 1, 1, 5),
    _CInetIcmpOutMsgs_Type()
)
cInetIcmpOutMsgs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cInetIcmpOutMsgs.setStatus("current")
if mibBuilder.loadTexts:
    cInetIcmpOutMsgs.setDescription("The total number of ICMP messages which the entity received. Note that this counter includes all those counted by inetIcmpOutErrors.")
_CInetIcmpOutErrors_Type = Counter32
_CInetIcmpOutErrors_Object = MibTableColumn
cInetIcmpOutErrors = _CInetIcmpOutErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 3, 1, 1, 6),
    _CInetIcmpOutErrors_Type()
)
cInetIcmpOutErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cInetIcmpOutErrors.setStatus("current")
if mibBuilder.loadTexts:
    cInetIcmpOutErrors.setDescription("The number of ICMP messages which this entity did not send due to problems discovered within ICMP such as a lack of buffers. This value should not include errors discovered outside the ICMP layer such as the inability of IP to route the resultant datagram. In some implementations there may be no types of error which contribute to this counter's value.")
_CInetIcmpMsgTable_Object = MibTable
cInetIcmpMsgTable = _CInetIcmpMsgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cInetIcmpMsgTable.setStatus("current")
if mibBuilder.loadTexts:
    cInetIcmpMsgTable.setDescription("The table of per-message ICMP counters. These counters may be kept per-interface and/or system-wide.")
_CInetIcmpMsgEntry_Object = MibTableRow
cInetIcmpMsgEntry = _CInetIcmpMsgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 3, 2, 1)
)
cInetIcmpMsgEntry.setIndexNames(
    (0, "CISCO-IETF-IP-MIB", "cInetIcmpMsgAFType"),
    (0, "CISCO-IETF-IP-MIB", "cInetIcmpMsgIfIndex"),
    (0, "CISCO-IETF-IP-MIB", "cInetIcmpMsgType"),
    (0, "CISCO-IETF-IP-MIB", "cInetIcmpMsgCode"),
)
if mibBuilder.loadTexts:
    cInetIcmpMsgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cInetIcmpMsgEntry.setDescription("A conceptual row in the inetIcmpMsgTable. A row with an inetIcmpMsgIfIndex value of zero indicates a system-wide value; a row with a non-zero cInetIcmpMsgIfIndex indicates an interface-specific value. A system may provide both system-wide and interface-specific values, in which case it is important to note that the system-wide value may not be equal to the sum of the interface-specific values across all interfaces due to e.g. dynamic interface creation/deletion. If the system keeps track of individual ICMP code values (e.g. destination unreachable, code administratively prohibited), it creates several rows for each inetIcmpMsgType, each with an appropriate value of cInetIcmpMsgCode. A row with the special value of cInetIcmpMsgCode, 256, counts all packets with type cInetIcmpMsgType that aren't counted in rows with a value of cInetIcmpMsgCode other than 256.")
_CInetIcmpMsgAFType_Type = InetAddressType
_CInetIcmpMsgAFType_Object = MibTableColumn
cInetIcmpMsgAFType = _CInetIcmpMsgAFType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 3, 2, 1, 1),
    _CInetIcmpMsgAFType_Type()
)
cInetIcmpMsgAFType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cInetIcmpMsgAFType.setStatus("current")
if mibBuilder.loadTexts:
    cInetIcmpMsgAFType.setDescription("The IP address family of the statistics.")
_CInetIcmpMsgIfIndex_Type = InterfaceIndexOrZero
_CInetIcmpMsgIfIndex_Object = MibTableColumn
cInetIcmpMsgIfIndex = _CInetIcmpMsgIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 3, 2, 1, 2),
    _CInetIcmpMsgIfIndex_Type()
)
cInetIcmpMsgIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cInetIcmpMsgIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cInetIcmpMsgIfIndex.setDescription("The ifindex of the interface, or zero for system-wide stats.")


class _CInetIcmpMsgType_Type(Integer32):
    """Custom type cInetIcmpMsgType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CInetIcmpMsgType_Type.__name__ = "Integer32"
_CInetIcmpMsgType_Object = MibTableColumn
cInetIcmpMsgType = _CInetIcmpMsgType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 3, 2, 1, 3),
    _CInetIcmpMsgType_Type()
)
cInetIcmpMsgType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cInetIcmpMsgType.setStatus("current")
if mibBuilder.loadTexts:
    cInetIcmpMsgType.setDescription("The ICMP type field of the message type being counted by this row.")


class _CInetIcmpMsgCode_Type(Integer32):
    """Custom type cInetIcmpMsgCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 256),
    )


_CInetIcmpMsgCode_Type.__name__ = "Integer32"
_CInetIcmpMsgCode_Object = MibTableColumn
cInetIcmpMsgCode = _CInetIcmpMsgCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 3, 2, 1, 4),
    _CInetIcmpMsgCode_Type()
)
cInetIcmpMsgCode.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cInetIcmpMsgCode.setStatus("current")
if mibBuilder.loadTexts:
    cInetIcmpMsgCode.setDescription("The ICMP code field of the message type being counted by this row, or the special value 256 if no specific ICMP code is counted by this row.")
_CInetIcmpMsgInPkts_Type = Counter32
_CInetIcmpMsgInPkts_Object = MibTableColumn
cInetIcmpMsgInPkts = _CInetIcmpMsgInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 3, 2, 1, 5),
    _CInetIcmpMsgInPkts_Type()
)
cInetIcmpMsgInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cInetIcmpMsgInPkts.setStatus("current")
if mibBuilder.loadTexts:
    cInetIcmpMsgInPkts.setDescription("The number of input packets for this AF, ifindex, type, code.")
_CInetIcmpMsgOutPkts_Type = Counter32
_CInetIcmpMsgOutPkts_Object = MibTableColumn
cInetIcmpMsgOutPkts = _CInetIcmpMsgOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 1, 3, 2, 1, 6),
    _CInetIcmpMsgOutPkts_Type()
)
cInetIcmpMsgOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cInetIcmpMsgOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    cInetIcmpMsgOutPkts.setDescription("The number of output packets for this AF, ifindex, type, code.")
_CiscoIpMIBConformance_ObjectIdentity = ObjectIdentity
ciscoIpMIBConformance = _CiscoIpMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 2)
)
_CiscoIpMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoIpMIBCompliances = _CiscoIpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 2, 1)
)
_CiscoIpMIBGroups_ObjectIdentity = ObjectIdentity
ciscoIpMIBGroups = _CiscoIpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 2, 2)
)

# Managed Objects groups

ciscoIpAddressPfxGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 2, 2, 1)
)
ciscoIpAddressPfxGroup.setObjects(
      *(("CISCO-IETF-IP-MIB", "cIpAddressPfxOrigin"),
        ("CISCO-IETF-IP-MIB", "cIpAddressPfxOnLinkFlag"),
        ("CISCO-IETF-IP-MIB", "cIpAddressPfxAutonomousFlag"),
        ("CISCO-IETF-IP-MIB", "cIpAddressPfxAdvPfdLifetime"),
        ("CISCO-IETF-IP-MIB", "cIpAddressPfxAdvValidLifetime"))
)
if mibBuilder.loadTexts:
    ciscoIpAddressPfxGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpAddressPfxGroup.setDescription("The ip version independent address prefix group of entries providing for basic management of IP prefixes.")

ciscoIpAddressGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 2, 2, 2)
)
ciscoIpAddressGroup.setObjects(
      *(("CISCO-IETF-IP-MIB", "cIpAddressIfIndex"),
        ("CISCO-IETF-IP-MIB", "cIpAddressType"),
        ("CISCO-IETF-IP-MIB", "cIpAddressPrefix"),
        ("CISCO-IETF-IP-MIB", "cIpAddressOrigin"),
        ("CISCO-IETF-IP-MIB", "cIpAddressStatus"))
)
if mibBuilder.loadTexts:
    ciscoIpAddressGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpAddressGroup.setDescription("The ip version independent address group of entries providing for basic management of IP addresses.")

ciscoInetNetToMediaGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 2, 2, 3)
)
ciscoInetNetToMediaGroup.setObjects(
      *(("CISCO-IETF-IP-MIB", "cInetNetToMediaPhysAddress"),
        ("CISCO-IETF-IP-MIB", "cInetNetToMediaLastUpdated"),
        ("CISCO-IETF-IP-MIB", "cInetNetToMediaType"),
        ("CISCO-IETF-IP-MIB", "cInetNetToMediaState"))
)
if mibBuilder.loadTexts:
    ciscoInetNetToMediaGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoInetNetToMediaGroup.setDescription("The group of entries providing IP address to physical address mapping.")

ciscoInetIcmpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 2, 2, 4)
)
ciscoInetIcmpGroup.setObjects(
      *(("CISCO-IETF-IP-MIB", "cInetIcmpInMsgs"),
        ("CISCO-IETF-IP-MIB", "cInetIcmpInErrors"),
        ("CISCO-IETF-IP-MIB", "cInetIcmpOutMsgs"),
        ("CISCO-IETF-IP-MIB", "cInetIcmpOutErrors"))
)
if mibBuilder.loadTexts:
    ciscoInetIcmpGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoInetIcmpGroup.setDescription("The group of entries providing version independent per-interface ICMP specific counters.")

ciscoInetIcmpMsgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 2, 2, 5)
)
ciscoInetIcmpMsgGroup.setObjects(
      *(("CISCO-IETF-IP-MIB", "cInetIcmpMsgInPkts"),
        ("CISCO-IETF-IP-MIB", "cInetIcmpMsgOutPkts"))
)
if mibBuilder.loadTexts:
    ciscoInetIcmpMsgGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoInetIcmpMsgGroup.setDescription("The group of entries providing version independent per-interface ICMP msg type specific counters.")

ciscoIpv6GeneralGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 2, 2, 6)
)
ciscoIpv6GeneralGroup.setObjects(
      *(("CISCO-IETF-IP-MIB", "cIpv6Forwarding"),
        ("CISCO-IETF-IP-MIB", "cIpv6DefaultHopLimit"))
)
if mibBuilder.loadTexts:
    ciscoIpv6GeneralGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpv6GeneralGroup.setDescription("The IPv6 group of objects providing for basic management of IPv6 entities.")

ciscoIpv6InterfaceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 2, 2, 7)
)
ciscoIpv6InterfaceGroup.setObjects(
      *(("CISCO-IETF-IP-MIB", "cIpv6InterfaceEffectiveMtu"),
        ("CISCO-IETF-IP-MIB", "cIpv6InterfaceReasmMaxSize"),
        ("CISCO-IETF-IP-MIB", "cIpv6InterfaceIdentifier"),
        ("CISCO-IETF-IP-MIB", "cIpv6InterfaceIdentifierLength"),
        ("CISCO-IETF-IP-MIB", "cIpv6InterfacePhysicalAddress"))
)
if mibBuilder.loadTexts:
    ciscoIpv6InterfaceGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpv6InterfaceGroup.setDescription("The IPv6 group of objects providing IPv6 interface specific statistics.")

ciscoIpv6ScopeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 2, 2, 8)
)
ciscoIpv6ScopeGroup.setObjects(
      *(("CISCO-IETF-IP-MIB", "cIpv6ScopeIdLinkLocal"),
        ("CISCO-IETF-IP-MIB", "cIpv6ScopeIdSubnetLocal"),
        ("CISCO-IETF-IP-MIB", "cIpv6ScopeIdAdminLocal"),
        ("CISCO-IETF-IP-MIB", "cIpv6ScopeIdSiteLocal"),
        ("CISCO-IETF-IP-MIB", "cIpv6ScopeId6"),
        ("CISCO-IETF-IP-MIB", "cIpv6ScopeId7"),
        ("CISCO-IETF-IP-MIB", "cIpv6ScopeIdOrganizationLocal"),
        ("CISCO-IETF-IP-MIB", "cIpv6ScopeId9"),
        ("CISCO-IETF-IP-MIB", "cIpv6ScopeIdA"),
        ("CISCO-IETF-IP-MIB", "cIpv6ScopeIdB"),
        ("CISCO-IETF-IP-MIB", "cIpv6ScopeIdC"),
        ("CISCO-IETF-IP-MIB", "cIpv6ScopeIdD"))
)
if mibBuilder.loadTexts:
    ciscoIpv6ScopeGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpv6ScopeGroup.setDescription("The group of objects for managing IPv6 scope zones.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoIpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 86, 2, 1, 1)
)
ciscoIpMIBCompliance.setObjects(
      *(("CISCO-IETF-IP-MIB", "ciscoIpAddressPfxGroup"),
        ("CISCO-IETF-IP-MIB", "ciscoIpAddressGroup"),
        ("CISCO-IETF-IP-MIB", "ciscoInetNetToMediaGroup"),
        ("CISCO-IETF-IP-MIB", "ciscoInetIcmpGroup"),
        ("CISCO-IETF-IP-MIB", "ciscoInetIcmpMsgGroup"),
        ("CISCO-IETF-IP-MIB", "ciscoIpv6GeneralGroup"),
        ("CISCO-IETF-IP-MIB", "ciscoIpv6InterfaceGroup"),
        ("CISCO-IETF-IP-MIB", "ciscoIpv6ScopeGroup"))
)
if mibBuilder.loadTexts:
    ciscoIpMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpMIBCompliance.setDescription("The compliance statement for systems which implement IPv6 OR IPv4.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-IP-MIB",
    **{"Ipv6AddrIfIdentifier": Ipv6AddrIfIdentifier,
       "ScopeId": ScopeId,
       "ciscoIetfIpMIB": ciscoIetfIpMIB,
       "ciscoIetfIpMIBObjects": ciscoIetfIpMIBObjects,
       "cIp": cIp,
       "cIpAddressPfxTable": cIpAddressPfxTable,
       "cIpAddressPfxEntry": cIpAddressPfxEntry,
       "cIpAddressPfxIfIndex": cIpAddressPfxIfIndex,
       "cIpAddressPfxType": cIpAddressPfxType,
       "cIpAddressPfxPfx": cIpAddressPfxPfx,
       "cIpAddressPfxLength": cIpAddressPfxLength,
       "cIpAddressPfxOrigin": cIpAddressPfxOrigin,
       "cIpAddressPfxOnLinkFlag": cIpAddressPfxOnLinkFlag,
       "cIpAddressPfxAutonomousFlag": cIpAddressPfxAutonomousFlag,
       "cIpAddressPfxAdvPfdLifetime": cIpAddressPfxAdvPfdLifetime,
       "cIpAddressPfxAdvValidLifetime": cIpAddressPfxAdvValidLifetime,
       "cIpAddressTable": cIpAddressTable,
       "cIpAddressEntry": cIpAddressEntry,
       "cIpAddressAddrType": cIpAddressAddrType,
       "cIpAddressAddr": cIpAddressAddr,
       "cIpAddressIfIndex": cIpAddressIfIndex,
       "cIpAddressType": cIpAddressType,
       "cIpAddressPrefix": cIpAddressPrefix,
       "cIpAddressOrigin": cIpAddressOrigin,
       "cIpAddressStatus": cIpAddressStatus,
       "cInetNetToMediaTable": cInetNetToMediaTable,
       "cInetNetToMediaEntry": cInetNetToMediaEntry,
       "cInetNetToMediaNetAddressType": cInetNetToMediaNetAddressType,
       "cInetNetToMediaNetAddress": cInetNetToMediaNetAddress,
       "cInetNetToMediaPhysAddress": cInetNetToMediaPhysAddress,
       "cInetNetToMediaLastUpdated": cInetNetToMediaLastUpdated,
       "cInetNetToMediaType": cInetNetToMediaType,
       "cInetNetToMediaState": cInetNetToMediaState,
       "cIpv6ScopeIdTable": cIpv6ScopeIdTable,
       "cIpv6ScopeIdEntry": cIpv6ScopeIdEntry,
       "cIpv6ScopeIdIfIndex": cIpv6ScopeIdIfIndex,
       "cIpv6ScopeIdLinkLocal": cIpv6ScopeIdLinkLocal,
       "cIpv6ScopeIdSubnetLocal": cIpv6ScopeIdSubnetLocal,
       "cIpv6ScopeIdAdminLocal": cIpv6ScopeIdAdminLocal,
       "cIpv6ScopeIdSiteLocal": cIpv6ScopeIdSiteLocal,
       "cIpv6ScopeId6": cIpv6ScopeId6,
       "cIpv6ScopeId7": cIpv6ScopeId7,
       "cIpv6ScopeIdOrganizationLocal": cIpv6ScopeIdOrganizationLocal,
       "cIpv6ScopeId9": cIpv6ScopeId9,
       "cIpv6ScopeIdA": cIpv6ScopeIdA,
       "cIpv6ScopeIdB": cIpv6ScopeIdB,
       "cIpv6ScopeIdC": cIpv6ScopeIdC,
       "cIpv6ScopeIdD": cIpv6ScopeIdD,
       "cIpv6": cIpv6,
       "cIpv6Forwarding": cIpv6Forwarding,
       "cIpv6DefaultHopLimit": cIpv6DefaultHopLimit,
       "cIpv6InterfaceTable": cIpv6InterfaceTable,
       "cIpv6InterfaceEntry": cIpv6InterfaceEntry,
       "cIpv6InterfaceIfIndex": cIpv6InterfaceIfIndex,
       "cIpv6InterfaceEffectiveMtu": cIpv6InterfaceEffectiveMtu,
       "cIpv6InterfaceReasmMaxSize": cIpv6InterfaceReasmMaxSize,
       "cIpv6InterfaceIdentifier": cIpv6InterfaceIdentifier,
       "cIpv6InterfaceIdentifierLength": cIpv6InterfaceIdentifierLength,
       "cIpv6InterfacePhysicalAddress": cIpv6InterfacePhysicalAddress,
       "cIcmp": cIcmp,
       "cInetIcmpTable": cInetIcmpTable,
       "cInetIcmpEntry": cInetIcmpEntry,
       "cInetIcmpAFType": cInetIcmpAFType,
       "cInetIcmpIfIndex": cInetIcmpIfIndex,
       "cInetIcmpInMsgs": cInetIcmpInMsgs,
       "cInetIcmpInErrors": cInetIcmpInErrors,
       "cInetIcmpOutMsgs": cInetIcmpOutMsgs,
       "cInetIcmpOutErrors": cInetIcmpOutErrors,
       "cInetIcmpMsgTable": cInetIcmpMsgTable,
       "cInetIcmpMsgEntry": cInetIcmpMsgEntry,
       "cInetIcmpMsgAFType": cInetIcmpMsgAFType,
       "cInetIcmpMsgIfIndex": cInetIcmpMsgIfIndex,
       "cInetIcmpMsgType": cInetIcmpMsgType,
       "cInetIcmpMsgCode": cInetIcmpMsgCode,
       "cInetIcmpMsgInPkts": cInetIcmpMsgInPkts,
       "cInetIcmpMsgOutPkts": cInetIcmpMsgOutPkts,
       "ciscoIpMIBConformance": ciscoIpMIBConformance,
       "ciscoIpMIBCompliances": ciscoIpMIBCompliances,
       "ciscoIpMIBCompliance": ciscoIpMIBCompliance,
       "ciscoIpMIBGroups": ciscoIpMIBGroups,
       "ciscoIpAddressPfxGroup": ciscoIpAddressPfxGroup,
       "ciscoIpAddressGroup": ciscoIpAddressGroup,
       "ciscoInetNetToMediaGroup": ciscoInetNetToMediaGroup,
       "ciscoInetIcmpGroup": ciscoInetIcmpGroup,
       "ciscoInetIcmpMsgGroup": ciscoInetIcmpMsgGroup,
       "ciscoIpv6GeneralGroup": ciscoIpv6GeneralGroup,
       "ciscoIpv6InterfaceGroup": ciscoIpv6InterfaceGroup,
       "ciscoIpv6ScopeGroup": ciscoIpv6ScopeGroup}
)
