# SNMP MIB module (CISCO-IETF-IPMROUTE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-IPMROUTE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:32:35 2026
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

(IANAipMRouteProtocol,
 IANAipRouteProtocol) = mibBuilder.importSymbols(
    "IANA-RTPROTO-MIB",
    "IANAipMRouteProtocol",
    "IANAipRouteProtocol")

(InterfaceIndex,
 InterfaceIndexOrZero) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "InterfaceIndexOrZero")

(InetAddress,
 InetAddressPrefixLength,
 InetAddressType,
 InetVersion) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressPrefixLength",
    "InetAddressType",
    "InetVersion")

(LanguageTag,) = mibBuilder.importSymbols(
    "IPMROUTE-STD-MIB",
    "LanguageTag")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoIetfIpMRouteMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 117)
)
if mibBuilder.loadTexts:
    ciscoIetfIpMRouteMIB.setRevisions(
        ("2006-08-24 00:00",
         "2004-12-02 00:00")
    )
if mibBuilder.loadTexts:
    ciscoIetfIpMRouteMIB.setLastUpdated("200608240000Z")
if mibBuilder.loadTexts:
    ciscoIetfIpMRouteMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIetfIpMRouteMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: cs-ipmulticast@cisco.com ")
if mibBuilder.loadTexts:
    ciscoIetfIpMRouteMIB.setDescription("Address family independent MIB module for management IP Multicast routing, but independent of the specific multicast routing protocol in use. This MIB module is based on RFC 2932 with additional MIB objects to make it a address family independent MIB. This Cisco MIB was created due to non availability of RFC or an Internet Draft which can provide address family independent MIB for IP Multicast Routing. This MIB may later be deprecated with a stable RFC or an Internet Draft This MIB module contains two scalars and five tables. The tables are: (1) The IP Multicast Route Table containing multicast routing information for IP datagrams sent by particular sources to the IP multicast groups known to a router. (2) The IP Multicast Routing Next Hop Table containing information on the next-hops for the routing IP multicast datagrams. Each entry is one of a list of next-hops on outgoing interfaces for particular sources sending to a particular multicast group address. (3) The IP Multicast Routing Interface Table containing multicast routing information specific to interfaces. (4) The IP Multicast Scope Boundary Table containing the boundaries configured for multicast scopes. (5) The IP Multicast Scope Name Table containing human-readable names of multicast scope. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CIpMRouteMIBObjects_ObjectIdentity = ObjectIdentity
cIpMRouteMIBObjects = _CIpMRouteMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1)
)
_CIpMRoute_ObjectIdentity = ObjectIdentity
cIpMRoute = _CIpMRoute_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1)
)


class _CIpMRouteEnable_Type(Integer32):
    """Custom type cIpMRouteEnable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CIpMRouteEnable_Type.__name__ = "Integer32"
_CIpMRouteEnable_Object = MibScalar
cIpMRouteEnable = _CIpMRouteEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 1),
    _CIpMRouteEnable_Type()
)
cIpMRouteEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIpMRouteEnable.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteEnable.setDescription("The enabled status of IP Multicast routing on this router.")
_CIpMRouteTable_Object = MibTable
cIpMRouteTable = _CIpMRouteTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cIpMRouteTable.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteTable.setDescription("The (conceptual) table containing multicast routing information for IP datagrams sent by particular sources to the IP multicast groups known to this router.")
_CIpMRouteEntry_Object = MibTableRow
cIpMRouteEntry = _CIpMRouteEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 2, 1)
)
cIpMRouteEntry.setIndexNames(
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteAddrType"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteGroup"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteSource"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteSourceMask"),
)
if mibBuilder.loadTexts:
    cIpMRouteEntry.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteEntry.setDescription("An entry (conceptual row) containing the multicast routing information for IP datagrams from a particular source and addressed to a particular IP multicast group address. Discontinuities in counters in this entry can be detected by observing the value of cIpMRouteUpTime.")
_CIpMRouteAddrType_Type = InetAddressType
_CIpMRouteAddrType_Object = MibTableColumn
cIpMRouteAddrType = _CIpMRouteAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 2, 1, 1),
    _CIpMRouteAddrType_Type()
)
cIpMRouteAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpMRouteAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteAddrType.setDescription("The type of InetAddress for the IP multicast group address for which this entry contains multicast routing information.")


class _CIpMRouteGroup_Type(InetAddress):
    """Custom type cIpMRouteGroup based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CIpMRouteGroup_Type.__name__ = "InetAddress"
_CIpMRouteGroup_Object = MibTableColumn
cIpMRouteGroup = _CIpMRouteGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 2, 1, 2),
    _CIpMRouteGroup_Type()
)
cIpMRouteGroup.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpMRouteGroup.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteGroup.setDescription("The IP multicast group address for which this entry contains multicast routing information.")


class _CIpMRouteSource_Type(InetAddress):
    """Custom type cIpMRouteSource based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CIpMRouteSource_Type.__name__ = "InetAddress"
_CIpMRouteSource_Object = MibTableColumn
cIpMRouteSource = _CIpMRouteSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 2, 1, 3),
    _CIpMRouteSource_Type()
)
cIpMRouteSource.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpMRouteSource.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteSource.setDescription("The network address which when combined with the corresponding value of cIpMRouteSourceMask identifies the sources for which this entry contains multicast routing information. The address of 0:: indicates shared-tree entry.")
_CIpMRouteSourceMask_Type = InetAddressPrefixLength
_CIpMRouteSourceMask_Object = MibTableColumn
cIpMRouteSourceMask = _CIpMRouteSourceMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 2, 1, 4),
    _CIpMRouteSourceMask_Type()
)
cIpMRouteSourceMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpMRouteSourceMask.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteSourceMask.setDescription("The network mask which when combined with the corresponding value of cIpMRouteSource identifies the sources for which this entry contains multicast routing information.")


class _CIpMRouteUpstreamNeighbor_Type(InetAddress):
    """Custom type cIpMRouteUpstreamNeighbor based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CIpMRouteUpstreamNeighbor_Type.__name__ = "InetAddress"
_CIpMRouteUpstreamNeighbor_Object = MibTableColumn
cIpMRouteUpstreamNeighbor = _CIpMRouteUpstreamNeighbor_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 2, 1, 5),
    _CIpMRouteUpstreamNeighbor_Type()
)
cIpMRouteUpstreamNeighbor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteUpstreamNeighbor.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteUpstreamNeighbor.setDescription("The address of the upstream neighbor (e.g., RPF neighbor) from which IP datagrams from these sources to this multicast address are received, or 0:: if the upstream neighbor is unknown.")
_CIpMRouteInIfIndex_Type = InterfaceIndexOrZero
_CIpMRouteInIfIndex_Object = MibTableColumn
cIpMRouteInIfIndex = _CIpMRouteInIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 2, 1, 6),
    _CIpMRouteInIfIndex_Type()
)
cIpMRouteInIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteInIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteInIfIndex.setDescription("The value of ifIndex for the interface on which IP datagrams sent by these sources to this multicast address are received (i.e., RPF Interface).")
_CIpMRouteUpTime_Type = TimeTicks
_CIpMRouteUpTime_Object = MibTableColumn
cIpMRouteUpTime = _CIpMRouteUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 2, 1, 7),
    _CIpMRouteUpTime_Type()
)
cIpMRouteUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteUpTime.setDescription("The time since the multicast routing information represented by this entry was learned by the router.")
_CIpMRouteExpiryTime_Type = TimeTicks
_CIpMRouteExpiryTime_Object = MibTableColumn
cIpMRouteExpiryTime = _CIpMRouteExpiryTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 2, 1, 8),
    _CIpMRouteExpiryTime_Type()
)
cIpMRouteExpiryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteExpiryTime.setDescription("The minimum amount of time remaining before this entry will be aged out. The value 0 indicates that the entry is not subject to aging.")
_CIpMRoutePkts_Type = Counter32
_CIpMRoutePkts_Object = MibTableColumn
cIpMRoutePkts = _CIpMRoutePkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 2, 1, 9),
    _CIpMRoutePkts_Type()
)
cIpMRoutePkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRoutePkts.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRoutePkts.setDescription("The number of packets which this router has received from these sources and addressed to this multicast group address.")
_CIpMRouteDifferentInIfPackets_Type = Counter32
_CIpMRouteDifferentInIfPackets_Object = MibTableColumn
cIpMRouteDifferentInIfPackets = _CIpMRouteDifferentInIfPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 2, 1, 10),
    _CIpMRouteDifferentInIfPackets_Type()
)
cIpMRouteDifferentInIfPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteDifferentInIfPackets.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteDifferentInIfPackets.setDescription("The number of packets which this router has received from these sources and addressed to this multicast group address, which were dropped because they were not received on the interface indicated by cIpMRouteInIfIndex.")
_CIpMRouteOctets_Type = Counter32
_CIpMRouteOctets_Object = MibTableColumn
cIpMRouteOctets = _CIpMRouteOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 2, 1, 11),
    _CIpMRouteOctets_Type()
)
cIpMRouteOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteOctets.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteOctets.setDescription("The number of octets contained in IP datagrams which were received from these sources and addressed to this multicast group address, and which were forwarded by this router.")
_CIpMRouteProtocol_Type = IANAipMRouteProtocol
_CIpMRouteProtocol_Object = MibTableColumn
cIpMRouteProtocol = _CIpMRouteProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 2, 1, 12),
    _CIpMRouteProtocol_Type()
)
cIpMRouteProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteProtocol.setDescription("The multicast routing protocol via which this multicast forwarding entry was learned.")
_CIpMRouteRtProto_Type = IANAipRouteProtocol
_CIpMRouteRtProto_Object = MibTableColumn
cIpMRouteRtProto = _CIpMRouteRtProto_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 2, 1, 13),
    _CIpMRouteRtProto_Type()
)
cIpMRouteRtProto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteRtProto.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteRtProto.setDescription("The routing mechanism via which the route used to find the upstream or parent interface for this multicast forwarding entry was learned. Inclusion of values for routing protocols is not intended to imply that those protocols need be supported.")


class _CIpMRouteRtAddress_Type(InetAddress):
    """Custom type cIpMRouteRtAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CIpMRouteRtAddress_Type.__name__ = "InetAddress"
_CIpMRouteRtAddress_Object = MibTableColumn
cIpMRouteRtAddress = _CIpMRouteRtAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 2, 1, 14),
    _CIpMRouteRtAddress_Type()
)
cIpMRouteRtAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteRtAddress.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteRtAddress.setDescription("The address portion of the route used to find the upstream or parent interface for this multicast forwarding entry.")
_CIpMRouteRtMask_Type = InetAddressPrefixLength
_CIpMRouteRtMask_Object = MibTableColumn
cIpMRouteRtMask = _CIpMRouteRtMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 2, 1, 15),
    _CIpMRouteRtMask_Type()
)
cIpMRouteRtMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteRtMask.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteRtMask.setDescription("The mask associated with the route used to find the upstream or parent interface for this multicast forwarding entry.")


class _CIpMRouteRtType_Type(Integer32):
    """Custom type cIpMRouteRtType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("unicast", 1),
          ("multicast", 2))
    )


_CIpMRouteRtType_Type.__name__ = "Integer32"
_CIpMRouteRtType_Object = MibTableColumn
cIpMRouteRtType = _CIpMRouteRtType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 2, 1, 16),
    _CIpMRouteRtType_Type()
)
cIpMRouteRtType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteRtType.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteRtType.setDescription("The reason the given route was placed in the (logical) multicast Routing Information Base (RIB). A value of unicast means that the route would normally be placed only in the unicast RIB, but was placed in the multicast RIB (instead or in addition) due to local configuration, such as when running PIM over RIP. A value of multicast means that the route was explicitly added to the multicast RIB by the routing protocol, such as Multiprotocol BGP or DVMRP.")
_CIpMRouteHCOctets_Type = Counter64
_CIpMRouteHCOctets_Object = MibTableColumn
cIpMRouteHCOctets = _CIpMRouteHCOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 2, 1, 17),
    _CIpMRouteHCOctets_Type()
)
cIpMRouteHCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteHCOctets.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteHCOctets.setDescription("The number of octets contained in IP datagrams which were received from these sources and addressed to this multicast group address, and which were forwarded by this router. This object is a 64-bit version of cIpMRouteOctets.")
_CIpMRouteNextHopTable_Object = MibTable
cIpMRouteNextHopTable = _CIpMRouteNextHopTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cIpMRouteNextHopTable.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteNextHopTable.setDescription("The (conceptual) table containing information on the next- hops on outgoing interfaces for routing IP multicast datagrams. Each entry is one of a list of next-hops on outgoing interfaces for particular sources sending to a particular multicast group address.")
_CIpMRouteNextHopEntry_Object = MibTableRow
cIpMRouteNextHopEntry = _CIpMRouteNextHopEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 3, 1)
)
cIpMRouteNextHopEntry.setIndexNames(
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteNextHopAddrType"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteNextHopGroup"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteNextHopSource"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteNextHopSourceMask"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteNextHopIfIndex"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteNextHopAddress"),
)
if mibBuilder.loadTexts:
    cIpMRouteNextHopEntry.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteNextHopEntry.setDescription("An entry (conceptual row) in the list of next-hops on outgoing interfaces to which IP multicast datagrams from particular sources to a IP multicast group address are routed. Discontinuities in counters in this entry can be detected by observing the value of cIpMRouteUpTime.")
_CIpMRouteNextHopAddrType_Type = InetAddressType
_CIpMRouteNextHopAddrType_Object = MibTableColumn
cIpMRouteNextHopAddrType = _CIpMRouteNextHopAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 3, 1, 1),
    _CIpMRouteNextHopAddrType_Type()
)
cIpMRouteNextHopAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpMRouteNextHopAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteNextHopAddrType.setDescription("The type of InetAddress representing the IP multicast group.")


class _CIpMRouteNextHopGroup_Type(InetAddress):
    """Custom type cIpMRouteNextHopGroup based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CIpMRouteNextHopGroup_Type.__name__ = "InetAddress"
_CIpMRouteNextHopGroup_Object = MibTableColumn
cIpMRouteNextHopGroup = _CIpMRouteNextHopGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 3, 1, 2),
    _CIpMRouteNextHopGroup_Type()
)
cIpMRouteNextHopGroup.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpMRouteNextHopGroup.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteNextHopGroup.setDescription("The IP multicast group for which this entry specifies a next-hop on an outgoing interface.")


class _CIpMRouteNextHopSource_Type(InetAddress):
    """Custom type cIpMRouteNextHopSource based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CIpMRouteNextHopSource_Type.__name__ = "InetAddress"
_CIpMRouteNextHopSource_Object = MibTableColumn
cIpMRouteNextHopSource = _CIpMRouteNextHopSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 3, 1, 3),
    _CIpMRouteNextHopSource_Type()
)
cIpMRouteNextHopSource.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpMRouteNextHopSource.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteNextHopSource.setDescription("The network address which when combined with the corresponding value of cIpMRouteNextHopSourceMask identifies the sources for which this entry specifies a next-hop on an outgoing interface.")
_CIpMRouteNextHopSourceMask_Type = InetAddressPrefixLength
_CIpMRouteNextHopSourceMask_Object = MibTableColumn
cIpMRouteNextHopSourceMask = _CIpMRouteNextHopSourceMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 3, 1, 4),
    _CIpMRouteNextHopSourceMask_Type()
)
cIpMRouteNextHopSourceMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpMRouteNextHopSourceMask.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteNextHopSourceMask.setDescription("The network mask which when combined with the corresponding value of cIpMRouteNextHopSource identifies the sources for which this entry specifies a next-hop on an outgoing interface.")
_CIpMRouteNextHopIfIndex_Type = InterfaceIndex
_CIpMRouteNextHopIfIndex_Object = MibTableColumn
cIpMRouteNextHopIfIndex = _CIpMRouteNextHopIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 3, 1, 5),
    _CIpMRouteNextHopIfIndex_Type()
)
cIpMRouteNextHopIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpMRouteNextHopIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteNextHopIfIndex.setDescription("The ifIndex value of the interface for the outgoing interface for this next-hop.")


class _CIpMRouteNextHopAddress_Type(InetAddress):
    """Custom type cIpMRouteNextHopAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CIpMRouteNextHopAddress_Type.__name__ = "InetAddress"
_CIpMRouteNextHopAddress_Object = MibTableColumn
cIpMRouteNextHopAddress = _CIpMRouteNextHopAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 3, 1, 6),
    _CIpMRouteNextHopAddress_Type()
)
cIpMRouteNextHopAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpMRouteNextHopAddress.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteNextHopAddress.setDescription("The address of the next-hop specific to this entry. For most interfaces, this is identical to cIpMRouteNextHopGroup. NBMA interfaces, however, may have multiple next-hop addresses out a single outgoing interface.")


class _CIpMRouteNextHopState_Type(Integer32):
    """Custom type cIpMRouteNextHopState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("pruned", 1),
          ("forwarding", 2))
    )


_CIpMRouteNextHopState_Type.__name__ = "Integer32"
_CIpMRouteNextHopState_Object = MibTableColumn
cIpMRouteNextHopState = _CIpMRouteNextHopState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 3, 1, 7),
    _CIpMRouteNextHopState_Type()
)
cIpMRouteNextHopState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteNextHopState.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteNextHopState.setDescription("An indication of whether the outgoing interface and next- hop represented by this entry is currently being used to forward IP datagrams. The value 'forwarding' indicates it is currently being used; the value 'pruned' indicates it is not.")
_CIpMRouteNextHopUpTime_Type = TimeTicks
_CIpMRouteNextHopUpTime_Object = MibTableColumn
cIpMRouteNextHopUpTime = _CIpMRouteNextHopUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 3, 1, 8),
    _CIpMRouteNextHopUpTime_Type()
)
cIpMRouteNextHopUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteNextHopUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteNextHopUpTime.setDescription("The time since the multicast routing information represented by this entry was learned by the router.")
_CIpMRouteNextHopExpiryTime_Type = TimeTicks
_CIpMRouteNextHopExpiryTime_Object = MibTableColumn
cIpMRouteNextHopExpiryTime = _CIpMRouteNextHopExpiryTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 3, 1, 9),
    _CIpMRouteNextHopExpiryTime_Type()
)
cIpMRouteNextHopExpiryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteNextHopExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteNextHopExpiryTime.setDescription("The minimum amount of time remaining before this entry will be aged out. If cIpMRouteNextHopState is pruned(1), the remaining time until the prune expires and the state reverts to forwarding(2). Otherwise, the remaining time until this entry is removed from the table. The time remaining may be copied from cIpMRouteExpiryTime if the protocol in use for this entry does not specify next-hop timers. The value 0 indicates that the entry is not subject to aging.")


class _CIpMRouteNextHopClosestHops_Type(Integer32):
    """Custom type cIpMRouteNextHopClosestHops based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CIpMRouteNextHopClosestHops_Type.__name__ = "Integer32"
_CIpMRouteNextHopClosestHops_Object = MibTableColumn
cIpMRouteNextHopClosestHops = _CIpMRouteNextHopClosestHops_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 3, 1, 10),
    _CIpMRouteNextHopClosestHops_Type()
)
cIpMRouteNextHopClosestHops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteNextHopClosestHops.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteNextHopClosestHops.setDescription("The minimum number of hops between this router and any member of this IP multicast group reached via this next-hop on this outgoing interface. Any IP multicast datagrams for the group which have a TTL less than this number of hops will not be forwarded to this next-hop.")
_CIpMRouteNextHopProtocol_Type = IANAipMRouteProtocol
_CIpMRouteNextHopProtocol_Object = MibTableColumn
cIpMRouteNextHopProtocol = _CIpMRouteNextHopProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 3, 1, 11),
    _CIpMRouteNextHopProtocol_Type()
)
cIpMRouteNextHopProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteNextHopProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteNextHopProtocol.setDescription("The routing mechanism via which this next-hop was learned.")
_CIpMRouteNextHopPkts_Type = Counter32
_CIpMRouteNextHopPkts_Object = MibTableColumn
cIpMRouteNextHopPkts = _CIpMRouteNextHopPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 3, 1, 12),
    _CIpMRouteNextHopPkts_Type()
)
cIpMRouteNextHopPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteNextHopPkts.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteNextHopPkts.setDescription("The number of packets which have been forwarded using this route.")
_CIpMRouteInterfaceTable_Object = MibTable
cIpMRouteInterfaceTable = _CIpMRouteInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cIpMRouteInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceTable.setDescription("The (conceptual) table containing multicast routing information specific to interfaces.")
_CIpMRouteInterfaceEntry_Object = MibTableRow
cIpMRouteInterfaceEntry = _CIpMRouteInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 4, 1)
)
cIpMRouteInterfaceEntry.setIndexNames(
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteInterfaceIfIndex"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteInterfaceIPVersion"),
)
if mibBuilder.loadTexts:
    cIpMRouteInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceEntry.setDescription("An entry (conceptual row) containing the multicast routing information for a particular interface.")
_CIpMRouteInterfaceIfIndex_Type = InterfaceIndex
_CIpMRouteInterfaceIfIndex_Object = MibTableColumn
cIpMRouteInterfaceIfIndex = _CIpMRouteInterfaceIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 4, 1, 1),
    _CIpMRouteInterfaceIfIndex_Type()
)
cIpMRouteInterfaceIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceIfIndex.setDescription("The ifIndex value of the interface for which this entry contains information.")
_CIpMRouteInterfaceIPVersion_Type = InetVersion
_CIpMRouteInterfaceIPVersion_Object = MibTableColumn
cIpMRouteInterfaceIPVersion = _CIpMRouteInterfaceIPVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 4, 1, 2),
    _CIpMRouteInterfaceIPVersion_Type()
)
cIpMRouteInterfaceIPVersion.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceIPVersion.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceIPVersion.setDescription("The IP version of this row.")


class _CIpMRouteInterfaceTtl_Type(Integer32):
    """Custom type cIpMRouteInterfaceTtl based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CIpMRouteInterfaceTtl_Type.__name__ = "Integer32"
_CIpMRouteInterfaceTtl_Object = MibTableColumn
cIpMRouteInterfaceTtl = _CIpMRouteInterfaceTtl_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 4, 1, 3),
    _CIpMRouteInterfaceTtl_Type()
)
cIpMRouteInterfaceTtl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceTtl.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceTtl.setDescription("The datagram TTL threshold for the interface. Any IP multicast datagrams with a TTL less than this threshold will not be forwarded out the interface. The default value of 0 means all multicast packets are forwarded out the interface.")
_CIpMRouteInterfaceProtocol_Type = IANAipMRouteProtocol
_CIpMRouteInterfaceProtocol_Object = MibTableColumn
cIpMRouteInterfaceProtocol = _CIpMRouteInterfaceProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 4, 1, 4),
    _CIpMRouteInterfaceProtocol_Type()
)
cIpMRouteInterfaceProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceProtocol.setDescription("The routing protocol running on this interface.")


class _CIpMRouteInterfaceRateLimit_Type(Integer32):
    """Custom type cIpMRouteInterfaceRateLimit based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 429496295),
    )


_CIpMRouteInterfaceRateLimit_Type.__name__ = "Integer32"
_CIpMRouteInterfaceRateLimit_Object = MibTableColumn
cIpMRouteInterfaceRateLimit = _CIpMRouteInterfaceRateLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 4, 1, 5),
    _CIpMRouteInterfaceRateLimit_Type()
)
cIpMRouteInterfaceRateLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceRateLimit.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceRateLimit.setDescription("The rate-limit, in kilobits per second, of forwarded multicast traffic on the interface. A rate-limit of 0 indicates that no rate limiting is done.")
_CIpMRouteInterfaceInMcastPkts_Type = Counter32
_CIpMRouteInterfaceInMcastPkts_Object = MibTableColumn
cIpMRouteInterfaceInMcastPkts = _CIpMRouteInterfaceInMcastPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 4, 1, 6),
    _CIpMRouteInterfaceInMcastPkts_Type()
)
cIpMRouteInterfaceInMcastPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceInMcastPkts.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceInMcastPkts.setDescription("The number of multicast packets that have arrived on the interfaces. This object is similar to ifInPkts in the Interfaces MIB, except that only multicast packets are counted.")
_CIpMRouteInterfaceOutMcastPkts_Type = Counter32
_CIpMRouteInterfaceOutMcastPkts_Object = MibTableColumn
cIpMRouteInterfaceOutMcastPkts = _CIpMRouteInterfaceOutMcastPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 4, 1, 7),
    _CIpMRouteInterfaceOutMcastPkts_Type()
)
cIpMRouteInterfaceOutMcastPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceOutMcastPkts.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceOutMcastPkts.setDescription("The number of multicast packets that have been sent on the interface.")
_CIpMRouteInterfaceInMcastOctets_Type = Counter32
_CIpMRouteInterfaceInMcastOctets_Object = MibTableColumn
cIpMRouteInterfaceInMcastOctets = _CIpMRouteInterfaceInMcastOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 4, 1, 8),
    _CIpMRouteInterfaceInMcastOctets_Type()
)
cIpMRouteInterfaceInMcastOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceInMcastOctets.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceInMcastOctets.setDescription("The number of octets of multicast packets that have arrived on the interface, including framing characters. This object is similar to ifInOctets in the Interfaces MIB, except that only multicast packets are counted.")
_CIpMRouteInterfaceOutMcastOctets_Type = Counter32
_CIpMRouteInterfaceOutMcastOctets_Object = MibTableColumn
cIpMRouteInterfaceOutMcastOctets = _CIpMRouteInterfaceOutMcastOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 4, 1, 9),
    _CIpMRouteInterfaceOutMcastOctets_Type()
)
cIpMRouteInterfaceOutMcastOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceOutMcastOctets.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceOutMcastOctets.setDescription("The number of octets of multicast packets that have been sent on the interface.")
_CIpMRouteInterfaceHCInMOctets_Type = Counter64
_CIpMRouteInterfaceHCInMOctets_Object = MibTableColumn
cIpMRouteInterfaceHCInMOctets = _CIpMRouteInterfaceHCInMOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 4, 1, 10),
    _CIpMRouteInterfaceHCInMOctets_Type()
)
cIpMRouteInterfaceHCInMOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceHCInMOctets.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceHCInMOctets.setDescription("The number of octets of multicast packets that have arrived on the interface, including framing characters. This object is a 64-bit version of cIpMRouteInterfaceInMcastOctets. It is similar to ifHCInOctets in the Interfaces MIB, except that only multicast packets are counted.")
_CIpMRouteInterfaceHCOutMOctets_Type = Counter64
_CIpMRouteInterfaceHCOutMOctets_Object = MibTableColumn
cIpMRouteInterfaceHCOutMOctets = _CIpMRouteInterfaceHCOutMOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 4, 1, 11),
    _CIpMRouteInterfaceHCOutMOctets_Type()
)
cIpMRouteInterfaceHCOutMOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceHCOutMOctets.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceHCOutMOctets.setDescription("The number of octets of multicast packets that have been sent on the interface. This object is a 64-bit version of cIpMRouteInterfaceOutMcastOctets.")
_CIpMRouteInterfaceHCInMPkts_Type = Counter64
_CIpMRouteInterfaceHCInMPkts_Object = MibTableColumn
cIpMRouteInterfaceHCInMPkts = _CIpMRouteInterfaceHCInMPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 4, 1, 12),
    _CIpMRouteInterfaceHCInMPkts_Type()
)
cIpMRouteInterfaceHCInMPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceHCInMPkts.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceHCInMPkts.setDescription("The number of multicast packets that have arrived on the interfaces. This object is a 64-bit version of cIpMRouteInterfaceInMcastPkts. This object is similar to ifInPkts in the Interfaces MIB, except that only multicast packets are counted.")
_CIpMRouteInterfaceHCOutMPkts_Type = Counter64
_CIpMRouteInterfaceHCOutMPkts_Object = MibTableColumn
cIpMRouteInterfaceHCOutMPkts = _CIpMRouteInterfaceHCOutMPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 4, 1, 13),
    _CIpMRouteInterfaceHCOutMPkts_Type()
)
cIpMRouteInterfaceHCOutMPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceHCOutMPkts.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteInterfaceHCOutMPkts.setDescription("The number of multicast packets that have been sent on the interface. This object is a 64-bit version of cIpMRouteInterfaceOutMcastPkts.")
_CIpMRouteBoundaryTable_Object = MibTable
cIpMRouteBoundaryTable = _CIpMRouteBoundaryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 5)
)
if mibBuilder.loadTexts:
    cIpMRouteBoundaryTable.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteBoundaryTable.setDescription("The (conceptual) table listing the router's scoped multicast address boundaries.")
_CIpMRouteBoundaryEntry_Object = MibTableRow
cIpMRouteBoundaryEntry = _CIpMRouteBoundaryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 5, 1)
)
cIpMRouteBoundaryEntry.setIndexNames(
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteBoundaryScopeId"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteBoundaryIfIndex"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteBoundaryAddressType"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteBoundaryAddress"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteBoundaryAddressMask"),
)
if mibBuilder.loadTexts:
    cIpMRouteBoundaryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteBoundaryEntry.setDescription("An entry (conceptual row) in the cIpMRouteBoundaryTable representing a scoped boundary.")


class _CIpMRouteBoundaryScopeId_Type(Integer32):
    """Custom type cIpMRouteBoundaryScopeId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )


_CIpMRouteBoundaryScopeId_Type.__name__ = "Integer32"
_CIpMRouteBoundaryScopeId_Object = MibTableColumn
cIpMRouteBoundaryScopeId = _CIpMRouteBoundaryScopeId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 5, 1, 1),
    _CIpMRouteBoundaryScopeId_Type()
)
cIpMRouteBoundaryScopeId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpMRouteBoundaryScopeId.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteBoundaryScopeId.setDescription("The scope value in the Group address to which this boundary applies. Packets with a destination address in the address/mask range associated with this scope will not be forwarded out the interface associated with the cIpMRouteBondaryIfIndex. This object is valid only for IPv6 and should take on only values 3-15. In IPv4, the value must be set to zero.")
_CIpMRouteBoundaryIfIndex_Type = InterfaceIndex
_CIpMRouteBoundaryIfIndex_Object = MibTableColumn
cIpMRouteBoundaryIfIndex = _CIpMRouteBoundaryIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 5, 1, 2),
    _CIpMRouteBoundaryIfIndex_Type()
)
cIpMRouteBoundaryIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpMRouteBoundaryIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteBoundaryIfIndex.setDescription("The IfIndex value for the interface to which this boundary applies. Packets with a destination address in the associated address/mask range will not be forwarded out this interface.")
_CIpMRouteBoundaryAddressType_Type = InetAddressType
_CIpMRouteBoundaryAddressType_Object = MibTableColumn
cIpMRouteBoundaryAddressType = _CIpMRouteBoundaryAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 5, 1, 3),
    _CIpMRouteBoundaryAddressType_Type()
)
cIpMRouteBoundaryAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpMRouteBoundaryAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteBoundaryAddressType.setDescription("The type of InetAddress representing the cIpMRouteBoundaryAddress.")


class _CIpMRouteBoundaryAddress_Type(InetAddress):
    """Custom type cIpMRouteBoundaryAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CIpMRouteBoundaryAddress_Type.__name__ = "InetAddress"
_CIpMRouteBoundaryAddress_Object = MibTableColumn
cIpMRouteBoundaryAddress = _CIpMRouteBoundaryAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 5, 1, 4),
    _CIpMRouteBoundaryAddress_Type()
)
cIpMRouteBoundaryAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpMRouteBoundaryAddress.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteBoundaryAddress.setDescription("The group address which when combined with the corresponding value of cIpMRouteBoundaryAddressMask identifies the group range for which the scoped boundary exists.")
_CIpMRouteBoundaryAddressMask_Type = InetAddressPrefixLength
_CIpMRouteBoundaryAddressMask_Object = MibTableColumn
cIpMRouteBoundaryAddressMask = _CIpMRouteBoundaryAddressMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 5, 1, 5),
    _CIpMRouteBoundaryAddressMask_Type()
)
cIpMRouteBoundaryAddressMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpMRouteBoundaryAddressMask.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteBoundaryAddressMask.setDescription("The group address mask which when combined with the corresponding value of cIpMRouteBoundaryAddress identifies the group range for which the scoped boundary exists.")
_CIpMRouteBoundaryNameString_Type = SnmpAdminString
_CIpMRouteBoundaryNameString_Object = MibTableColumn
cIpMRouteBoundaryNameString = _CIpMRouteBoundaryNameString_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 5, 1, 6),
    _CIpMRouteBoundaryNameString_Type()
)
cIpMRouteBoundaryNameString.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cIpMRouteBoundaryNameString.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteBoundaryNameString.setDescription("The textual name associated with the multicast scope. The value of this object should be suitable for displaying to end-users, such as when allocating a multicast address in this scope.")
_CIpMRouteBoundaryStatus_Type = RowStatus
_CIpMRouteBoundaryStatus_Object = MibTableColumn
cIpMRouteBoundaryStatus = _CIpMRouteBoundaryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 5, 1, 7),
    _CIpMRouteBoundaryStatus_Type()
)
cIpMRouteBoundaryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cIpMRouteBoundaryStatus.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteBoundaryStatus.setDescription("The status of this row, by which new entries may be created, or old entries deleted from this table.")
_CIpMRouteScopeNameTable_Object = MibTable
cIpMRouteScopeNameTable = _CIpMRouteScopeNameTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 6)
)
if mibBuilder.loadTexts:
    cIpMRouteScopeNameTable.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteScopeNameTable.setDescription("The (conceptual) table listing the multicast scope names.")
_CIpMRouteScopeNameEntry_Object = MibTableRow
cIpMRouteScopeNameEntry = _CIpMRouteScopeNameEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 6, 1)
)
cIpMRouteScopeNameEntry.setIndexNames(
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteScopeNameAddressType"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteScopeNameAddress"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteScopeNameAddressMask"),
    (1, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteScopeNameLanguage"),
)
if mibBuilder.loadTexts:
    cIpMRouteScopeNameEntry.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteScopeNameEntry.setDescription("An entry (conceptual row) in the cIpMRouteScopeNameTable representing a multicast scope name.")
_CIpMRouteScopeNameAddressType_Type = InetAddressType
_CIpMRouteScopeNameAddressType_Object = MibTableColumn
cIpMRouteScopeNameAddressType = _CIpMRouteScopeNameAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 6, 1, 1),
    _CIpMRouteScopeNameAddressType_Type()
)
cIpMRouteScopeNameAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpMRouteScopeNameAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteScopeNameAddressType.setDescription("The type of InetAddress representing cIpMRouteScopeNameAddress.")


class _CIpMRouteScopeNameAddress_Type(InetAddress):
    """Custom type cIpMRouteScopeNameAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CIpMRouteScopeNameAddress_Type.__name__ = "InetAddress"
_CIpMRouteScopeNameAddress_Object = MibTableColumn
cIpMRouteScopeNameAddress = _CIpMRouteScopeNameAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 6, 1, 2),
    _CIpMRouteScopeNameAddress_Type()
)
cIpMRouteScopeNameAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpMRouteScopeNameAddress.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteScopeNameAddress.setDescription("The group address which when combined with the corresponding value of cIpMRouteScopeNameAddressMask identifies the group range associated with the multicast scope.")
_CIpMRouteScopeNameAddressMask_Type = InetAddressPrefixLength
_CIpMRouteScopeNameAddressMask_Object = MibTableColumn
cIpMRouteScopeNameAddressMask = _CIpMRouteScopeNameAddressMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 6, 1, 3),
    _CIpMRouteScopeNameAddressMask_Type()
)
cIpMRouteScopeNameAddressMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpMRouteScopeNameAddressMask.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteScopeNameAddressMask.setDescription("The group address mask which when combined with the corresponding value of cIpMRouteScopeNameAddress identifies the group range associated with the multicast scope.")
_CIpMRouteScopeNameLanguage_Type = LanguageTag
_CIpMRouteScopeNameLanguage_Object = MibTableColumn
cIpMRouteScopeNameLanguage = _CIpMRouteScopeNameLanguage_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 6, 1, 4),
    _CIpMRouteScopeNameLanguage_Type()
)
cIpMRouteScopeNameLanguage.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIpMRouteScopeNameLanguage.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteScopeNameLanguage.setDescription("The RFC 1766-style language tag associated with the scope name.")
_CIpMRouteScopeNameString_Type = SnmpAdminString
_CIpMRouteScopeNameString_Object = MibTableColumn
cIpMRouteScopeNameString = _CIpMRouteScopeNameString_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 6, 1, 5),
    _CIpMRouteScopeNameString_Type()
)
cIpMRouteScopeNameString.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cIpMRouteScopeNameString.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteScopeNameString.setDescription("The textual name associated with the multicast scope. The value of this object should be suitable for displaying to end-users, such as when allocating a multicast address in this scope.")


class _CIpMRouteScopeNameDefault_Type(TruthValue):
    """Custom type cIpMRouteScopeNameDefault based on TruthValue"""
    defaultValue = 2


_CIpMRouteScopeNameDefault_Type.__name__ = "TruthValue"
_CIpMRouteScopeNameDefault_Object = MibTableColumn
cIpMRouteScopeNameDefault = _CIpMRouteScopeNameDefault_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 6, 1, 6),
    _CIpMRouteScopeNameDefault_Type()
)
cIpMRouteScopeNameDefault.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cIpMRouteScopeNameDefault.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteScopeNameDefault.setDescription("If true, indicates a preference that the name in the following language should be used by applications if no name is available in a desired language.")
_CIpMRouteScopeNameStatus_Type = RowStatus
_CIpMRouteScopeNameStatus_Object = MibTableColumn
cIpMRouteScopeNameStatus = _CIpMRouteScopeNameStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 6, 1, 7),
    _CIpMRouteScopeNameStatus_Type()
)
cIpMRouteScopeNameStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cIpMRouteScopeNameStatus.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteScopeNameStatus.setDescription("The status of this row, by which new entries may be created, or old entries deleted from this table.")
_CIpMRouteEntryCount_Type = Gauge32
_CIpMRouteEntryCount_Object = MibScalar
cIpMRouteEntryCount = _CIpMRouteEntryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 1, 1, 7),
    _CIpMRouteEntryCount_Type()
)
cIpMRouteEntryCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIpMRouteEntryCount.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteEntryCount.setDescription("The number of rows in the cIpMRouteTable. This can be used to monitor the multicast routing table size.")
_CIpMRouteMIBConformance_ObjectIdentity = ObjectIdentity
cIpMRouteMIBConformance = _CIpMRouteMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 2)
)
_CIpMRouteMIBCompliances_ObjectIdentity = ObjectIdentity
cIpMRouteMIBCompliances = _CIpMRouteMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 2, 1)
)
_CIpMRouteMIBGroups_ObjectIdentity = ObjectIdentity
cIpMRouteMIBGroups = _CIpMRouteMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 2, 2)
)

# Managed Objects groups

cIpMRouteMIBBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 2, 2, 1)
)
cIpMRouteMIBBasicGroup.setObjects(
      *(("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteEnable"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteEntryCount"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteUpstreamNeighbor"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteInIfIndex"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteUpTime"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteExpiryTime"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteNextHopState"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteNextHopUpTime"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteNextHopExpiryTime"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteNextHopProtocol"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteInterfaceTtl"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteInterfaceProtocol"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteInterfaceRateLimit"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteInterfaceInMcastPkts"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteInterfaceOutMcastPkts"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteInterfaceInMcastOctets"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteInterfaceOutMcastOctets"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteProtocol"))
)
if mibBuilder.loadTexts:
    cIpMRouteMIBBasicGroup.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteMIBBasicGroup.setDescription("A collection of objects to support basic management of IP Multicast routing.")

cIpMRouteMIBHopCountGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 2, 2, 2)
)
cIpMRouteMIBHopCountGroup.setObjects(
    ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteNextHopClosestHops")
)
if mibBuilder.loadTexts:
    cIpMRouteMIBHopCountGroup.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteMIBHopCountGroup.setDescription("A collection of objects to support management of the use of hop counts in IP Multicast routing.")

cIpMRouteMIBBoundaryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 2, 2, 3)
)
cIpMRouteMIBBoundaryGroup.setObjects(
      *(("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteBoundaryStatus"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteScopeNameString"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteScopeNameDefault"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteScopeNameStatus"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteBoundaryNameString"))
)
if mibBuilder.loadTexts:
    cIpMRouteMIBBoundaryGroup.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteMIBBoundaryGroup.setDescription("A collection of objects to support management of scoped multicast address boundaries.")

cIpMRouteMIBPktsOutGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 2, 2, 4)
)
cIpMRouteMIBPktsOutGroup.setObjects(
    ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteNextHopPkts")
)
if mibBuilder.loadTexts:
    cIpMRouteMIBPktsOutGroup.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteMIBPktsOutGroup.setDescription("A collection of objects to support management of packet counters for each outgoing interface entry of a route.")

cIpMRouteMIBHCInterfaceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 2, 2, 5)
)
cIpMRouteMIBHCInterfaceGroup.setObjects(
      *(("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteInterfaceHCInMOctets"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteInterfaceHCOutMOctets"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteHCOctets"))
)
if mibBuilder.loadTexts:
    cIpMRouteMIBHCInterfaceGroup.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteMIBHCInterfaceGroup.setDescription("A collection of objects providing information specific to high speed (greater than 20,000,000 bits/second) network interfaces.")

cIpMRouteMIBRouteGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 2, 2, 6)
)
cIpMRouteMIBRouteGroup.setObjects(
      *(("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteRtProto"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteRtAddress"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteRtMask"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteRtType"))
)
if mibBuilder.loadTexts:
    cIpMRouteMIBRouteGroup.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteMIBRouteGroup.setDescription("A collection of objects providing information on the relationship between multicast routing information, and the IP Forwarding Table.")

cIpMRouteMIBPktsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 2, 2, 7)
)
cIpMRouteMIBPktsGroup.setObjects(
      *(("CISCO-IETF-IPMROUTE-MIB", "cIpMRoutePkts"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteDifferentInIfPackets"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteOctets"))
)
if mibBuilder.loadTexts:
    cIpMRouteMIBPktsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteMIBPktsGroup.setDescription("A collection of objects to support management of packet counters for each forwarding entry.")

cIpMRouteMIBHCInterfaceGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 2, 2, 8)
)
cIpMRouteMIBHCInterfaceGroupSup1.setObjects(
      *(("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteInterfaceHCInMPkts"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteInterfaceHCOutMPkts"))
)
if mibBuilder.loadTexts:
    cIpMRouteMIBHCInterfaceGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cIpMRouteMIBHCInterfaceGroupSup1.setDescription("A collection of objects providing information specific to high speed (greater than 20,000,000 bits/second) network interfaces.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cIpMRouteMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 2, 1, 1)
)
cIpMRouteMIBCompliance.setObjects(
      *(("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteMIBBasicGroup"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteMIBRouteGroup"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteMIBBoundaryGroup"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteMIBHCInterfaceGroup"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteMIBHopCountGroup"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteMIBPktsOutGroup"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteMIBPktsGroup"))
)
if mibBuilder.loadTexts:
    cIpMRouteMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cIpMRouteMIBCompliance.setDescription("The compliance statement for the IP Multicast Routing MIB.")

cIpMRouteMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 117, 2, 1, 2)
)
cIpMRouteMIBComplianceRev1.setObjects(
      *(("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteMIBBasicGroup"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteMIBRouteGroup"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteMIBBoundaryGroup"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteMIBHCInterfaceGroup"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteMIBHopCountGroup"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteMIBPktsOutGroup"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteMIBPktsGroup"),
        ("CISCO-IETF-IPMROUTE-MIB", "cIpMRouteMIBHCInterfaceGroupSup1"))
)
if mibBuilder.loadTexts:
    cIpMRouteMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cIpMRouteMIBComplianceRev1.setDescription("The compliance statement for the IP Multicast Routing MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-IPMROUTE-MIB",
    **{"ciscoIetfIpMRouteMIB": ciscoIetfIpMRouteMIB,
       "cIpMRouteMIBObjects": cIpMRouteMIBObjects,
       "cIpMRoute": cIpMRoute,
       "cIpMRouteEnable": cIpMRouteEnable,
       "cIpMRouteTable": cIpMRouteTable,
       "cIpMRouteEntry": cIpMRouteEntry,
       "cIpMRouteAddrType": cIpMRouteAddrType,
       "cIpMRouteGroup": cIpMRouteGroup,
       "cIpMRouteSource": cIpMRouteSource,
       "cIpMRouteSourceMask": cIpMRouteSourceMask,
       "cIpMRouteUpstreamNeighbor": cIpMRouteUpstreamNeighbor,
       "cIpMRouteInIfIndex": cIpMRouteInIfIndex,
       "cIpMRouteUpTime": cIpMRouteUpTime,
       "cIpMRouteExpiryTime": cIpMRouteExpiryTime,
       "cIpMRoutePkts": cIpMRoutePkts,
       "cIpMRouteDifferentInIfPackets": cIpMRouteDifferentInIfPackets,
       "cIpMRouteOctets": cIpMRouteOctets,
       "cIpMRouteProtocol": cIpMRouteProtocol,
       "cIpMRouteRtProto": cIpMRouteRtProto,
       "cIpMRouteRtAddress": cIpMRouteRtAddress,
       "cIpMRouteRtMask": cIpMRouteRtMask,
       "cIpMRouteRtType": cIpMRouteRtType,
       "cIpMRouteHCOctets": cIpMRouteHCOctets,
       "cIpMRouteNextHopTable": cIpMRouteNextHopTable,
       "cIpMRouteNextHopEntry": cIpMRouteNextHopEntry,
       "cIpMRouteNextHopAddrType": cIpMRouteNextHopAddrType,
       "cIpMRouteNextHopGroup": cIpMRouteNextHopGroup,
       "cIpMRouteNextHopSource": cIpMRouteNextHopSource,
       "cIpMRouteNextHopSourceMask": cIpMRouteNextHopSourceMask,
       "cIpMRouteNextHopIfIndex": cIpMRouteNextHopIfIndex,
       "cIpMRouteNextHopAddress": cIpMRouteNextHopAddress,
       "cIpMRouteNextHopState": cIpMRouteNextHopState,
       "cIpMRouteNextHopUpTime": cIpMRouteNextHopUpTime,
       "cIpMRouteNextHopExpiryTime": cIpMRouteNextHopExpiryTime,
       "cIpMRouteNextHopClosestHops": cIpMRouteNextHopClosestHops,
       "cIpMRouteNextHopProtocol": cIpMRouteNextHopProtocol,
       "cIpMRouteNextHopPkts": cIpMRouteNextHopPkts,
       "cIpMRouteInterfaceTable": cIpMRouteInterfaceTable,
       "cIpMRouteInterfaceEntry": cIpMRouteInterfaceEntry,
       "cIpMRouteInterfaceIfIndex": cIpMRouteInterfaceIfIndex,
       "cIpMRouteInterfaceIPVersion": cIpMRouteInterfaceIPVersion,
       "cIpMRouteInterfaceTtl": cIpMRouteInterfaceTtl,
       "cIpMRouteInterfaceProtocol": cIpMRouteInterfaceProtocol,
       "cIpMRouteInterfaceRateLimit": cIpMRouteInterfaceRateLimit,
       "cIpMRouteInterfaceInMcastPkts": cIpMRouteInterfaceInMcastPkts,
       "cIpMRouteInterfaceOutMcastPkts": cIpMRouteInterfaceOutMcastPkts,
       "cIpMRouteInterfaceInMcastOctets": cIpMRouteInterfaceInMcastOctets,
       "cIpMRouteInterfaceOutMcastOctets": cIpMRouteInterfaceOutMcastOctets,
       "cIpMRouteInterfaceHCInMOctets": cIpMRouteInterfaceHCInMOctets,
       "cIpMRouteInterfaceHCOutMOctets": cIpMRouteInterfaceHCOutMOctets,
       "cIpMRouteInterfaceHCInMPkts": cIpMRouteInterfaceHCInMPkts,
       "cIpMRouteInterfaceHCOutMPkts": cIpMRouteInterfaceHCOutMPkts,
       "cIpMRouteBoundaryTable": cIpMRouteBoundaryTable,
       "cIpMRouteBoundaryEntry": cIpMRouteBoundaryEntry,
       "cIpMRouteBoundaryScopeId": cIpMRouteBoundaryScopeId,
       "cIpMRouteBoundaryIfIndex": cIpMRouteBoundaryIfIndex,
       "cIpMRouteBoundaryAddressType": cIpMRouteBoundaryAddressType,
       "cIpMRouteBoundaryAddress": cIpMRouteBoundaryAddress,
       "cIpMRouteBoundaryAddressMask": cIpMRouteBoundaryAddressMask,
       "cIpMRouteBoundaryNameString": cIpMRouteBoundaryNameString,
       "cIpMRouteBoundaryStatus": cIpMRouteBoundaryStatus,
       "cIpMRouteScopeNameTable": cIpMRouteScopeNameTable,
       "cIpMRouteScopeNameEntry": cIpMRouteScopeNameEntry,
       "cIpMRouteScopeNameAddressType": cIpMRouteScopeNameAddressType,
       "cIpMRouteScopeNameAddress": cIpMRouteScopeNameAddress,
       "cIpMRouteScopeNameAddressMask": cIpMRouteScopeNameAddressMask,
       "cIpMRouteScopeNameLanguage": cIpMRouteScopeNameLanguage,
       "cIpMRouteScopeNameString": cIpMRouteScopeNameString,
       "cIpMRouteScopeNameDefault": cIpMRouteScopeNameDefault,
       "cIpMRouteScopeNameStatus": cIpMRouteScopeNameStatus,
       "cIpMRouteEntryCount": cIpMRouteEntryCount,
       "cIpMRouteMIBConformance": cIpMRouteMIBConformance,
       "cIpMRouteMIBCompliances": cIpMRouteMIBCompliances,
       "cIpMRouteMIBCompliance": cIpMRouteMIBCompliance,
       "cIpMRouteMIBComplianceRev1": cIpMRouteMIBComplianceRev1,
       "cIpMRouteMIBGroups": cIpMRouteMIBGroups,
       "cIpMRouteMIBBasicGroup": cIpMRouteMIBBasicGroup,
       "cIpMRouteMIBHopCountGroup": cIpMRouteMIBHopCountGroup,
       "cIpMRouteMIBBoundaryGroup": cIpMRouteMIBBoundaryGroup,
       "cIpMRouteMIBPktsOutGroup": cIpMRouteMIBPktsOutGroup,
       "cIpMRouteMIBHCInterfaceGroup": cIpMRouteMIBHCInterfaceGroup,
       "cIpMRouteMIBRouteGroup": cIpMRouteMIBRouteGroup,
       "cIpMRouteMIBPktsGroup": cIpMRouteMIBPktsGroup,
       "cIpMRouteMIBHCInterfaceGroupSup1": cIpMRouteMIBHCInterfaceGroupSup1}
)
