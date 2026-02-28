# SNMP MIB module (IPMROUTE-STD-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\IPMROUTE-STD-MIB.my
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

ipMRouteStdMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 83)
)
if mibBuilder.loadTexts:
    ipMRouteStdMIB.setRevisions(
        ("2000-09-22 00:00",)
    )
if mibBuilder.loadTexts:
    ipMRouteStdMIB.setLastUpdated("200009220000Z")
if mibBuilder.loadTexts:
    ipMRouteStdMIB.setOrganization("IETF IDMR Working Group")
if mibBuilder.loadTexts:
    ipMRouteStdMIB.setContactInfo(" Dave Thaler Microsoft Corporation One Microsoft Way Redmond, WA 98052-6399 US Phone: +1 425 703 8835 EMail: dthaler@microsoft.com")
if mibBuilder.loadTexts:
    ipMRouteStdMIB.setDescription("The MIB module for management of IP Multicast routing, but independent of the specific multicast routing protocol in use.")


# Types definitions


# TEXTUAL-CONVENTIONS



class LanguageTag(TextualConvention, OctetString):
    status = "current"
    displayHint = "100a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 100),
    )

    if mibBuilder.loadTexts:
        description = "An RFC 1766-style language tag, with all alphabetic characters converted to lowercase. This restriction is intended to make the lexical ordering imposed by SNMP useful when applied to language tags. Note that it is theoretically possible for a valid language tag to exceed the allowed length of this syntax, and thus be impossible to represent with this syntax. Sampling of language tags in current use on the Internet suggests that this limit does not pose a serious problem in practice."


# MIB Managed Objects in the order of their OIDs

_IpMRouteMIBObjects_ObjectIdentity = ObjectIdentity
ipMRouteMIBObjects = _IpMRouteMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 83, 1)
)
_IpMRoute_ObjectIdentity = ObjectIdentity
ipMRoute = _IpMRoute_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 83, 1, 1)
)


class _IpMRouteEnable_Type(Integer32):
    """Custom type ipMRouteEnable based on Integer32"""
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


_IpMRouteEnable_Type.__name__ = "Integer32"
_IpMRouteEnable_Object = MibScalar
ipMRouteEnable = _IpMRouteEnable_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 1),
    _IpMRouteEnable_Type()
)
ipMRouteEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ipMRouteEnable.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteEnable.setDescription("The enabled status of IP Multicast routing on this router.")
_IpMRouteTable_Object = MibTable
ipMRouteTable = _IpMRouteTable_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 2)
)
if mibBuilder.loadTexts:
    ipMRouteTable.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteTable.setDescription("The (conceptual) table containing multicast routing information for IP datagrams sent by particular sources to the IP multicast groups known to this router.")
_IpMRouteEntry_Object = MibTableRow
ipMRouteEntry = _IpMRouteEntry_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 2, 1)
)
ipMRouteEntry.setIndexNames(
    (0, "IPMROUTE-STD-MIB", "ipMRouteGroup"),
    (0, "IPMROUTE-STD-MIB", "ipMRouteSource"),
    (0, "IPMROUTE-STD-MIB", "ipMRouteSourceMask"),
)
if mibBuilder.loadTexts:
    ipMRouteEntry.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteEntry.setDescription("An entry (conceptual row) containing the multicast routing information for IP datagrams from a particular source and addressed to a particular IP multicast group address. Discontinuities in counters in this entry can be detected by observing the value of ipMRouteUpTime.")
_IpMRouteGroup_Type = IpAddress
_IpMRouteGroup_Object = MibTableColumn
ipMRouteGroup = _IpMRouteGroup_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 2, 1, 1),
    _IpMRouteGroup_Type()
)
ipMRouteGroup.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMRouteGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteGroup.setDescription("The IP multicast group address for which this entry contains multicast routing information.")
_IpMRouteSource_Type = IpAddress
_IpMRouteSource_Object = MibTableColumn
ipMRouteSource = _IpMRouteSource_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 2, 1, 2),
    _IpMRouteSource_Type()
)
ipMRouteSource.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMRouteSource.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteSource.setDescription("The network address which when combined with the corresponding value of ipMRouteSourceMask identifies the sources for which this entry contains multicast routing information.")
_IpMRouteSourceMask_Type = IpAddress
_IpMRouteSourceMask_Object = MibTableColumn
ipMRouteSourceMask = _IpMRouteSourceMask_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 2, 1, 3),
    _IpMRouteSourceMask_Type()
)
ipMRouteSourceMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMRouteSourceMask.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteSourceMask.setDescription("The network mask which when combined with the corresponding value of ipMRouteSource identifies the sources for which this entry contains multicast routing information.")
_IpMRouteUpstreamNeighbor_Type = IpAddress
_IpMRouteUpstreamNeighbor_Object = MibTableColumn
ipMRouteUpstreamNeighbor = _IpMRouteUpstreamNeighbor_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 2, 1, 4),
    _IpMRouteUpstreamNeighbor_Type()
)
ipMRouteUpstreamNeighbor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteUpstreamNeighbor.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteUpstreamNeighbor.setDescription("The address of the upstream neighbor (e.g., RPF neighbor) from which IP datagrams from these sources to this multicast address are received, or 0.0.0.0 if the upstream neighbor is unknown (e.g., in CBT).")
_IpMRouteInIfIndex_Type = InterfaceIndexOrZero
_IpMRouteInIfIndex_Object = MibTableColumn
ipMRouteInIfIndex = _IpMRouteInIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 2, 1, 5),
    _IpMRouteInIfIndex_Type()
)
ipMRouteInIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteInIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteInIfIndex.setDescription("The value of ifIndex for the interface on which IP datagrams sent by these sources to this multicast address are received. A value of 0 indicates that datagrams are not subject to an incoming interface check, but may be accepted on multiple interfaces (e.g., in CBT).")
_IpMRouteUpTime_Type = TimeTicks
_IpMRouteUpTime_Object = MibTableColumn
ipMRouteUpTime = _IpMRouteUpTime_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 2, 1, 6),
    _IpMRouteUpTime_Type()
)
ipMRouteUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteUpTime.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteUpTime.setDescription("The time since the multicast routing information represented by this entry was learned by the router.")
_IpMRouteExpiryTime_Type = TimeTicks
_IpMRouteExpiryTime_Object = MibTableColumn
ipMRouteExpiryTime = _IpMRouteExpiryTime_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 2, 1, 7),
    _IpMRouteExpiryTime_Type()
)
ipMRouteExpiryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteExpiryTime.setDescription("The minimum amount of time remaining before this entry will be aged out. The value 0 indicates that the entry is not subject to aging.")
_IpMRoutePkts_Type = Counter32
_IpMRoutePkts_Object = MibTableColumn
ipMRoutePkts = _IpMRoutePkts_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 2, 1, 8),
    _IpMRoutePkts_Type()
)
ipMRoutePkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRoutePkts.setStatus("current")
if mibBuilder.loadTexts:
    ipMRoutePkts.setDescription("The number of packets which this router has received from these sources and addressed to this multicast group address.")
_IpMRouteDifferentInIfPackets_Type = Counter32
_IpMRouteDifferentInIfPackets_Object = MibTableColumn
ipMRouteDifferentInIfPackets = _IpMRouteDifferentInIfPackets_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 2, 1, 9),
    _IpMRouteDifferentInIfPackets_Type()
)
ipMRouteDifferentInIfPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteDifferentInIfPackets.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteDifferentInIfPackets.setDescription("The number of packets which this router has received from these sources and addressed to this multicast group address, which were dropped because they were not received on the interface indicated by ipMRouteInIfIndex. Packets which are not subject to an incoming interface check (e.g., using CBT) are not counted.")
_IpMRouteOctets_Type = Counter32
_IpMRouteOctets_Object = MibTableColumn
ipMRouteOctets = _IpMRouteOctets_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 2, 1, 10),
    _IpMRouteOctets_Type()
)
ipMRouteOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteOctets.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteOctets.setDescription("The number of octets contained in IP datagrams which were received from these sources and addressed to this multicast group address, and which were forwarded by this router.")
_IpMRouteProtocol_Type = IANAipMRouteProtocol
_IpMRouteProtocol_Object = MibTableColumn
ipMRouteProtocol = _IpMRouteProtocol_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 2, 1, 11),
    _IpMRouteProtocol_Type()
)
ipMRouteProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteProtocol.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteProtocol.setDescription("The multicast routing protocol via which this multicast forwarding entry was learned.")
_IpMRouteRtProto_Type = IANAipRouteProtocol
_IpMRouteRtProto_Object = MibTableColumn
ipMRouteRtProto = _IpMRouteRtProto_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 2, 1, 12),
    _IpMRouteRtProto_Type()
)
ipMRouteRtProto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteRtProto.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteRtProto.setDescription("The routing mechanism via which the route used to find the upstream or parent interface for this multicast forwarding entry was learned. Inclusion of values for routing protocols is not intended to imply that those protocols need be supported.")
_IpMRouteRtAddress_Type = IpAddress
_IpMRouteRtAddress_Object = MibTableColumn
ipMRouteRtAddress = _IpMRouteRtAddress_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 2, 1, 13),
    _IpMRouteRtAddress_Type()
)
ipMRouteRtAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteRtAddress.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteRtAddress.setDescription("The address portion of the route used to find the upstream or parent interface for this multicast forwarding entry.")
_IpMRouteRtMask_Type = IpAddress
_IpMRouteRtMask_Object = MibTableColumn
ipMRouteRtMask = _IpMRouteRtMask_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 2, 1, 14),
    _IpMRouteRtMask_Type()
)
ipMRouteRtMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteRtMask.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteRtMask.setDescription("The mask associated with the route used to find the upstream or parent interface for this multicast forwarding entry.")


class _IpMRouteRtType_Type(Integer32):
    """Custom type ipMRouteRtType based on Integer32"""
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


_IpMRouteRtType_Type.__name__ = "Integer32"
_IpMRouteRtType_Object = MibTableColumn
ipMRouteRtType = _IpMRouteRtType_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 2, 1, 15),
    _IpMRouteRtType_Type()
)
ipMRouteRtType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteRtType.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteRtType.setDescription("The reason the given route was placed in the (logical) multicast Routing Information Base (RIB). A value of unicast means that the route would normally be placed only in the unicast RIB, but was placed in the multicast RIB (instead or in addition) due to local configuration, such as when running PIM over RIP. A value of multicast means that the route was explicitly added to the multicast RIB by the routing protocol, such as DVMRP or Multiprotocol BGP.")
_IpMRouteHCOctets_Type = Counter64
_IpMRouteHCOctets_Object = MibTableColumn
ipMRouteHCOctets = _IpMRouteHCOctets_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 2, 1, 16),
    _IpMRouteHCOctets_Type()
)
ipMRouteHCOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteHCOctets.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteHCOctets.setDescription("The number of octets contained in IP datagrams which were received from these sources and addressed to this multicast group address, and which were forwarded by this router. This object is a 64-bit version of ipMRouteOctets.")
_IpMRouteNextHopTable_Object = MibTable
ipMRouteNextHopTable = _IpMRouteNextHopTable_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 3)
)
if mibBuilder.loadTexts:
    ipMRouteNextHopTable.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteNextHopTable.setDescription("The (conceptual) table containing information on the next- hops on outgoing interfaces for routing IP multicast datagrams. Each entry is one of a list of next-hops on outgoing interfaces for particular sources sending to a particular multicast group address.")
_IpMRouteNextHopEntry_Object = MibTableRow
ipMRouteNextHopEntry = _IpMRouteNextHopEntry_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 3, 1)
)
ipMRouteNextHopEntry.setIndexNames(
    (0, "IPMROUTE-STD-MIB", "ipMRouteNextHopGroup"),
    (0, "IPMROUTE-STD-MIB", "ipMRouteNextHopSource"),
    (0, "IPMROUTE-STD-MIB", "ipMRouteNextHopSourceMask"),
    (0, "IPMROUTE-STD-MIB", "ipMRouteNextHopIfIndex"),
    (0, "IPMROUTE-STD-MIB", "ipMRouteNextHopAddress"),
)
if mibBuilder.loadTexts:
    ipMRouteNextHopEntry.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteNextHopEntry.setDescription("An entry (conceptual row) in the list of next-hops on outgoing interfaces to which IP multicast datagrams from particular sources to a IP multicast group address are routed. Discontinuities in counters in this entry can be detected by observing the value of ipMRouteUpTime.")
_IpMRouteNextHopGroup_Type = IpAddress
_IpMRouteNextHopGroup_Object = MibTableColumn
ipMRouteNextHopGroup = _IpMRouteNextHopGroup_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 3, 1, 1),
    _IpMRouteNextHopGroup_Type()
)
ipMRouteNextHopGroup.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMRouteNextHopGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteNextHopGroup.setDescription("The IP multicast group for which this entry specifies a next-hop on an outgoing interface.")
_IpMRouteNextHopSource_Type = IpAddress
_IpMRouteNextHopSource_Object = MibTableColumn
ipMRouteNextHopSource = _IpMRouteNextHopSource_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 3, 1, 2),
    _IpMRouteNextHopSource_Type()
)
ipMRouteNextHopSource.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMRouteNextHopSource.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteNextHopSource.setDescription("The network address which when combined with the corresponding value of ipMRouteNextHopSourceMask identifies the sources for which this entry specifies a next-hop on an outgoing interface.")
_IpMRouteNextHopSourceMask_Type = IpAddress
_IpMRouteNextHopSourceMask_Object = MibTableColumn
ipMRouteNextHopSourceMask = _IpMRouteNextHopSourceMask_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 3, 1, 3),
    _IpMRouteNextHopSourceMask_Type()
)
ipMRouteNextHopSourceMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMRouteNextHopSourceMask.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteNextHopSourceMask.setDescription("The network mask which when combined with the corresponding value of ipMRouteNextHopSource identifies the sources for which this entry specifies a next-hop on an outgoing interface.")
_IpMRouteNextHopIfIndex_Type = InterfaceIndex
_IpMRouteNextHopIfIndex_Object = MibTableColumn
ipMRouteNextHopIfIndex = _IpMRouteNextHopIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 3, 1, 4),
    _IpMRouteNextHopIfIndex_Type()
)
ipMRouteNextHopIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMRouteNextHopIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteNextHopIfIndex.setDescription("The ifIndex value of the interface for the outgoing interface for this next-hop.")
_IpMRouteNextHopAddress_Type = IpAddress
_IpMRouteNextHopAddress_Object = MibTableColumn
ipMRouteNextHopAddress = _IpMRouteNextHopAddress_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 3, 1, 5),
    _IpMRouteNextHopAddress_Type()
)
ipMRouteNextHopAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMRouteNextHopAddress.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteNextHopAddress.setDescription("The address of the next-hop specific to this entry. For most interfaces, this is identical to ipMRouteNextHopGroup. NBMA interfaces, however, may have multiple next-hop addresses out a single outgoing interface.")


class _IpMRouteNextHopState_Type(Integer32):
    """Custom type ipMRouteNextHopState based on Integer32"""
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


_IpMRouteNextHopState_Type.__name__ = "Integer32"
_IpMRouteNextHopState_Object = MibTableColumn
ipMRouteNextHopState = _IpMRouteNextHopState_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 3, 1, 6),
    _IpMRouteNextHopState_Type()
)
ipMRouteNextHopState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteNextHopState.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteNextHopState.setDescription("An indication of whether the outgoing interface and next- hop represented by this entry is currently being used to forward IP datagrams. The value 'forwarding' indicates it is currently being used; the value 'pruned' indicates it is not.")
_IpMRouteNextHopUpTime_Type = TimeTicks
_IpMRouteNextHopUpTime_Object = MibTableColumn
ipMRouteNextHopUpTime = _IpMRouteNextHopUpTime_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 3, 1, 7),
    _IpMRouteNextHopUpTime_Type()
)
ipMRouteNextHopUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteNextHopUpTime.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteNextHopUpTime.setDescription("The time since the multicast routing information represented by this entry was learned by the router.")
_IpMRouteNextHopExpiryTime_Type = TimeTicks
_IpMRouteNextHopExpiryTime_Object = MibTableColumn
ipMRouteNextHopExpiryTime = _IpMRouteNextHopExpiryTime_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 3, 1, 8),
    _IpMRouteNextHopExpiryTime_Type()
)
ipMRouteNextHopExpiryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteNextHopExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteNextHopExpiryTime.setDescription("The minimum amount of time remaining before this entry will be aged out. If ipMRouteNextHopState is pruned(1), the remaining time until the prune expires and the state reverts to forwarding(2). Otherwise, the remaining time until this entry is removed from the table. The time remaining may be copied from ipMRouteExpiryTime if the protocol in use for this entry does not specify next-hop timers. The value 0 indicates that the entry is not subject to aging.")
_IpMRouteNextHopClosestMemberHops_Type = Integer32
_IpMRouteNextHopClosestMemberHops_Object = MibTableColumn
ipMRouteNextHopClosestMemberHops = _IpMRouteNextHopClosestMemberHops_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 3, 1, 9),
    _IpMRouteNextHopClosestMemberHops_Type()
)
ipMRouteNextHopClosestMemberHops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteNextHopClosestMemberHops.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteNextHopClosestMemberHops.setDescription("The minimum number of hops between this router and any member of this IP multicast group reached via this next-hop on this outgoing interface. Any IP multicast datagrams for the group which have a TTL less than this number of hops will not be forwarded to this next-hop.")
_IpMRouteNextHopProtocol_Type = IANAipMRouteProtocol
_IpMRouteNextHopProtocol_Object = MibTableColumn
ipMRouteNextHopProtocol = _IpMRouteNextHopProtocol_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 3, 1, 10),
    _IpMRouteNextHopProtocol_Type()
)
ipMRouteNextHopProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteNextHopProtocol.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteNextHopProtocol.setDescription("The routing mechanism via which this next-hop was learned.")
_IpMRouteNextHopPkts_Type = Counter32
_IpMRouteNextHopPkts_Object = MibTableColumn
ipMRouteNextHopPkts = _IpMRouteNextHopPkts_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 3, 1, 11),
    _IpMRouteNextHopPkts_Type()
)
ipMRouteNextHopPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteNextHopPkts.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteNextHopPkts.setDescription("The number of packets which have been forwarded using this route.")
_IpMRouteInterfaceTable_Object = MibTable
ipMRouteInterfaceTable = _IpMRouteInterfaceTable_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 4)
)
if mibBuilder.loadTexts:
    ipMRouteInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteInterfaceTable.setDescription("The (conceptual) table containing multicast routing information specific to interfaces.")
_IpMRouteInterfaceEntry_Object = MibTableRow
ipMRouteInterfaceEntry = _IpMRouteInterfaceEntry_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 4, 1)
)
ipMRouteInterfaceEntry.setIndexNames(
    (0, "IPMROUTE-STD-MIB", "ipMRouteInterfaceIfIndex"),
)
if mibBuilder.loadTexts:
    ipMRouteInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteInterfaceEntry.setDescription("An entry (conceptual row) containing the multicast routing information for a particular interface.")
_IpMRouteInterfaceIfIndex_Type = InterfaceIndex
_IpMRouteInterfaceIfIndex_Object = MibTableColumn
ipMRouteInterfaceIfIndex = _IpMRouteInterfaceIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 4, 1, 1),
    _IpMRouteInterfaceIfIndex_Type()
)
ipMRouteInterfaceIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMRouteInterfaceIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteInterfaceIfIndex.setDescription("The ifIndex value of the interface for which this entry contains information.")


class _IpMRouteInterfaceTtl_Type(Integer32):
    """Custom type ipMRouteInterfaceTtl based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_IpMRouteInterfaceTtl_Type.__name__ = "Integer32"
_IpMRouteInterfaceTtl_Object = MibTableColumn
ipMRouteInterfaceTtl = _IpMRouteInterfaceTtl_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 4, 1, 2),
    _IpMRouteInterfaceTtl_Type()
)
ipMRouteInterfaceTtl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ipMRouteInterfaceTtl.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteInterfaceTtl.setDescription("The datagram TTL threshold for the interface. Any IP multicast datagrams with a TTL less than this threshold will not be forwarded out the interface. The default value of 0 means all multicast packets are forwarded out the interface.")
_IpMRouteInterfaceProtocol_Type = IANAipMRouteProtocol
_IpMRouteInterfaceProtocol_Object = MibTableColumn
ipMRouteInterfaceProtocol = _IpMRouteInterfaceProtocol_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 4, 1, 3),
    _IpMRouteInterfaceProtocol_Type()
)
ipMRouteInterfaceProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteInterfaceProtocol.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteInterfaceProtocol.setDescription("The routing protocol running on this interface.")


class _IpMRouteInterfaceRateLimit_Type(Integer32):
    """Custom type ipMRouteInterfaceRateLimit based on Integer32"""
    defaultValue = 0


_IpMRouteInterfaceRateLimit_Type.__name__ = "Integer32"
_IpMRouteInterfaceRateLimit_Object = MibTableColumn
ipMRouteInterfaceRateLimit = _IpMRouteInterfaceRateLimit_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 4, 1, 4),
    _IpMRouteInterfaceRateLimit_Type()
)
ipMRouteInterfaceRateLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ipMRouteInterfaceRateLimit.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteInterfaceRateLimit.setDescription("The rate-limit, in kilobits per second, of forwarded multicast traffic on the interface. A rate-limit of 0 indicates that no rate limiting is done.")
_IpMRouteInterfaceInMcastOctets_Type = Counter32
_IpMRouteInterfaceInMcastOctets_Object = MibTableColumn
ipMRouteInterfaceInMcastOctets = _IpMRouteInterfaceInMcastOctets_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 4, 1, 5),
    _IpMRouteInterfaceInMcastOctets_Type()
)
ipMRouteInterfaceInMcastOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteInterfaceInMcastOctets.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteInterfaceInMcastOctets.setDescription("The number of octets of multicast packets that have arrived on the interface, including framing characters. This object is similar to ifInOctets in the Interfaces MIB, except that only multicast packets are counted.")
_IpMRouteInterfaceOutMcastOctets_Type = Counter32
_IpMRouteInterfaceOutMcastOctets_Object = MibTableColumn
ipMRouteInterfaceOutMcastOctets = _IpMRouteInterfaceOutMcastOctets_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 4, 1, 6),
    _IpMRouteInterfaceOutMcastOctets_Type()
)
ipMRouteInterfaceOutMcastOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteInterfaceOutMcastOctets.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteInterfaceOutMcastOctets.setDescription("The number of octets of multicast packets that have been sent on the interface.")
_IpMRouteInterfaceHCInMcastOctets_Type = Counter64
_IpMRouteInterfaceHCInMcastOctets_Object = MibTableColumn
ipMRouteInterfaceHCInMcastOctets = _IpMRouteInterfaceHCInMcastOctets_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 4, 1, 7),
    _IpMRouteInterfaceHCInMcastOctets_Type()
)
ipMRouteInterfaceHCInMcastOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteInterfaceHCInMcastOctets.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteInterfaceHCInMcastOctets.setDescription("The number of octets of multicast packets that have arrived on the interface, including framing characters. This object is a 64-bit version of ipMRouteInterfaceInMcastOctets. It is similar to ifHCInOctets in the Interfaces MIB, except that only multicast packets are counted.")
_IpMRouteInterfaceHCOutMcastOctets_Type = Counter64
_IpMRouteInterfaceHCOutMcastOctets_Object = MibTableColumn
ipMRouteInterfaceHCOutMcastOctets = _IpMRouteInterfaceHCOutMcastOctets_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 4, 1, 8),
    _IpMRouteInterfaceHCOutMcastOctets_Type()
)
ipMRouteInterfaceHCOutMcastOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteInterfaceHCOutMcastOctets.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteInterfaceHCOutMcastOctets.setDescription("The number of octets of multicast packets that have been sent on the interface. This object is a 64-bit version of ipMRouteInterfaceOutMcastOctets.")
_IpMRouteBoundaryTable_Object = MibTable
ipMRouteBoundaryTable = _IpMRouteBoundaryTable_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 5)
)
if mibBuilder.loadTexts:
    ipMRouteBoundaryTable.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteBoundaryTable.setDescription("The (conceptual) table listing the router's scoped multicast address boundaries.")
_IpMRouteBoundaryEntry_Object = MibTableRow
ipMRouteBoundaryEntry = _IpMRouteBoundaryEntry_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 5, 1)
)
ipMRouteBoundaryEntry.setIndexNames(
    (0, "IPMROUTE-STD-MIB", "ipMRouteBoundaryIfIndex"),
    (0, "IPMROUTE-STD-MIB", "ipMRouteBoundaryAddress"),
    (0, "IPMROUTE-STD-MIB", "ipMRouteBoundaryAddressMask"),
)
if mibBuilder.loadTexts:
    ipMRouteBoundaryEntry.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteBoundaryEntry.setDescription("An entry (conceptual row) in the ipMRouteBoundaryTable representing a scoped boundary.")
_IpMRouteBoundaryIfIndex_Type = InterfaceIndex
_IpMRouteBoundaryIfIndex_Object = MibTableColumn
ipMRouteBoundaryIfIndex = _IpMRouteBoundaryIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 5, 1, 1),
    _IpMRouteBoundaryIfIndex_Type()
)
ipMRouteBoundaryIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMRouteBoundaryIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteBoundaryIfIndex.setDescription("The IfIndex value for the interface to which this boundary applies. Packets with a destination address in the associated address/mask range will not be forwarded out this interface.")
_IpMRouteBoundaryAddress_Type = IpAddress
_IpMRouteBoundaryAddress_Object = MibTableColumn
ipMRouteBoundaryAddress = _IpMRouteBoundaryAddress_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 5, 1, 2),
    _IpMRouteBoundaryAddress_Type()
)
ipMRouteBoundaryAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMRouteBoundaryAddress.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteBoundaryAddress.setDescription("The group address which when combined with the corresponding value of ipMRouteBoundaryAddressMask identifies the group range for which the scoped boundary exists. Scoped addresses must come from the range 239.x.x.x as specified in RFC 2365.")
_IpMRouteBoundaryAddressMask_Type = IpAddress
_IpMRouteBoundaryAddressMask_Object = MibTableColumn
ipMRouteBoundaryAddressMask = _IpMRouteBoundaryAddressMask_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 5, 1, 3),
    _IpMRouteBoundaryAddressMask_Type()
)
ipMRouteBoundaryAddressMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMRouteBoundaryAddressMask.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteBoundaryAddressMask.setDescription("The group address mask which when combined with the corresponding value of ipMRouteBoundaryAddress identifies the group range for which the scoped boundary exists.")
_IpMRouteBoundaryStatus_Type = RowStatus
_IpMRouteBoundaryStatus_Object = MibTableColumn
ipMRouteBoundaryStatus = _IpMRouteBoundaryStatus_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 5, 1, 4),
    _IpMRouteBoundaryStatus_Type()
)
ipMRouteBoundaryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ipMRouteBoundaryStatus.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteBoundaryStatus.setDescription("The status of this row, by which new entries may be created, or old entries deleted from this table.")
_IpMRouteScopeNameTable_Object = MibTable
ipMRouteScopeNameTable = _IpMRouteScopeNameTable_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 6)
)
if mibBuilder.loadTexts:
    ipMRouteScopeNameTable.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteScopeNameTable.setDescription("The (conceptual) table listing the multicast scope names.")
_IpMRouteScopeNameEntry_Object = MibTableRow
ipMRouteScopeNameEntry = _IpMRouteScopeNameEntry_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 6, 1)
)
ipMRouteScopeNameEntry.setIndexNames(
    (0, "IPMROUTE-STD-MIB", "ipMRouteScopeNameAddress"),
    (0, "IPMROUTE-STD-MIB", "ipMRouteScopeNameAddressMask"),
    (1, "IPMROUTE-STD-MIB", "ipMRouteScopeNameLanguage"),
)
if mibBuilder.loadTexts:
    ipMRouteScopeNameEntry.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteScopeNameEntry.setDescription("An entry (conceptual row) in the ipMRouteScopeNameTable representing a multicast scope name.")
_IpMRouteScopeNameAddress_Type = IpAddress
_IpMRouteScopeNameAddress_Object = MibTableColumn
ipMRouteScopeNameAddress = _IpMRouteScopeNameAddress_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 6, 1, 1),
    _IpMRouteScopeNameAddress_Type()
)
ipMRouteScopeNameAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMRouteScopeNameAddress.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteScopeNameAddress.setDescription("The group address which when combined with the corresponding value of ipMRouteScopeNameAddressMask identifies the group range associated with the multicast scope. Scoped addresses must come from the range 239.x.x.x.")
_IpMRouteScopeNameAddressMask_Type = IpAddress
_IpMRouteScopeNameAddressMask_Object = MibTableColumn
ipMRouteScopeNameAddressMask = _IpMRouteScopeNameAddressMask_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 6, 1, 2),
    _IpMRouteScopeNameAddressMask_Type()
)
ipMRouteScopeNameAddressMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMRouteScopeNameAddressMask.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteScopeNameAddressMask.setDescription("The group address mask which when combined with the corresponding value of ipMRouteScopeNameAddress identifies the group range associated with the multicast scope.")
_IpMRouteScopeNameLanguage_Type = LanguageTag
_IpMRouteScopeNameLanguage_Object = MibTableColumn
ipMRouteScopeNameLanguage = _IpMRouteScopeNameLanguage_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 6, 1, 3),
    _IpMRouteScopeNameLanguage_Type()
)
ipMRouteScopeNameLanguage.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipMRouteScopeNameLanguage.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteScopeNameLanguage.setDescription("The RFC 1766-style language tag associated with the scope name.")
_IpMRouteScopeNameString_Type = SnmpAdminString
_IpMRouteScopeNameString_Object = MibTableColumn
ipMRouteScopeNameString = _IpMRouteScopeNameString_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 6, 1, 4),
    _IpMRouteScopeNameString_Type()
)
ipMRouteScopeNameString.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ipMRouteScopeNameString.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteScopeNameString.setDescription("The textual name associated with the multicast scope. The value of this object should be suitable for displaying to end-users, such as when allocating a multicast address in this scope. When no name is specified, the default value of this object should be the string 239.x.x.x/y with x and y replaced appropriately to describe the address and mask length associated with the scope.")


class _IpMRouteScopeNameDefault_Type(TruthValue):
    """Custom type ipMRouteScopeNameDefault based on TruthValue"""
    defaultValue = 2


_IpMRouteScopeNameDefault_Type.__name__ = "TruthValue"
_IpMRouteScopeNameDefault_Object = MibTableColumn
ipMRouteScopeNameDefault = _IpMRouteScopeNameDefault_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 6, 1, 5),
    _IpMRouteScopeNameDefault_Type()
)
ipMRouteScopeNameDefault.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ipMRouteScopeNameDefault.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteScopeNameDefault.setDescription("If true, indicates a preference that the name in the following language should be used by applications if no name is available in a desired language.")
_IpMRouteScopeNameStatus_Type = RowStatus
_IpMRouteScopeNameStatus_Object = MibTableColumn
ipMRouteScopeNameStatus = _IpMRouteScopeNameStatus_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 6, 1, 6),
    _IpMRouteScopeNameStatus_Type()
)
ipMRouteScopeNameStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ipMRouteScopeNameStatus.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteScopeNameStatus.setDescription("The status of this row, by which new entries may be created, or old entries deleted from this table.")
_IpMRouteEntryCount_Type = Gauge32
_IpMRouteEntryCount_Object = MibScalar
ipMRouteEntryCount = _IpMRouteEntryCount_Object(
    (1, 3, 6, 1, 2, 1, 83, 1, 1, 7),
    _IpMRouteEntryCount_Type()
)
ipMRouteEntryCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipMRouteEntryCount.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteEntryCount.setDescription("The number of rows in the ipMRouteTable. This can be used to monitor the multicast routing table size.")
_IpMRouteMIBConformance_ObjectIdentity = ObjectIdentity
ipMRouteMIBConformance = _IpMRouteMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 83, 2)
)
_IpMRouteMIBCompliances_ObjectIdentity = ObjectIdentity
ipMRouteMIBCompliances = _IpMRouteMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 83, 2, 1)
)
_IpMRouteMIBGroups_ObjectIdentity = ObjectIdentity
ipMRouteMIBGroups = _IpMRouteMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 83, 2, 2)
)

# Managed Objects groups

ipMRouteMIBBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 83, 2, 2, 1)
)
ipMRouteMIBBasicGroup.setObjects(
      *(("IPMROUTE-STD-MIB", "ipMRouteEnable"),
        ("IPMROUTE-STD-MIB", "ipMRouteEntryCount"),
        ("IPMROUTE-STD-MIB", "ipMRouteUpstreamNeighbor"),
        ("IPMROUTE-STD-MIB", "ipMRouteInIfIndex"),
        ("IPMROUTE-STD-MIB", "ipMRouteUpTime"),
        ("IPMROUTE-STD-MIB", "ipMRouteExpiryTime"),
        ("IPMROUTE-STD-MIB", "ipMRouteNextHopState"),
        ("IPMROUTE-STD-MIB", "ipMRouteNextHopUpTime"),
        ("IPMROUTE-STD-MIB", "ipMRouteNextHopExpiryTime"),
        ("IPMROUTE-STD-MIB", "ipMRouteNextHopProtocol"),
        ("IPMROUTE-STD-MIB", "ipMRouteNextHopPkts"),
        ("IPMROUTE-STD-MIB", "ipMRouteInterfaceTtl"),
        ("IPMROUTE-STD-MIB", "ipMRouteInterfaceProtocol"),
        ("IPMROUTE-STD-MIB", "ipMRouteInterfaceRateLimit"),
        ("IPMROUTE-STD-MIB", "ipMRouteInterfaceInMcastOctets"),
        ("IPMROUTE-STD-MIB", "ipMRouteInterfaceOutMcastOctets"),
        ("IPMROUTE-STD-MIB", "ipMRouteProtocol"))
)
if mibBuilder.loadTexts:
    ipMRouteMIBBasicGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteMIBBasicGroup.setDescription("A collection of objects to support basic management of IP Multicast routing.")

ipMRouteMIBHopCountGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 83, 2, 2, 2)
)
ipMRouteMIBHopCountGroup.setObjects(
    ("IPMROUTE-STD-MIB", "ipMRouteNextHopClosestMemberHops")
)
if mibBuilder.loadTexts:
    ipMRouteMIBHopCountGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteMIBHopCountGroup.setDescription("A collection of objects to support management of the use of hop counts in IP Multicast routing.")

ipMRouteMIBBoundaryGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 83, 2, 2, 3)
)
ipMRouteMIBBoundaryGroup.setObjects(
      *(("IPMROUTE-STD-MIB", "ipMRouteBoundaryStatus"),
        ("IPMROUTE-STD-MIB", "ipMRouteScopeNameString"),
        ("IPMROUTE-STD-MIB", "ipMRouteScopeNameDefault"),
        ("IPMROUTE-STD-MIB", "ipMRouteScopeNameStatus"))
)
if mibBuilder.loadTexts:
    ipMRouteMIBBoundaryGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteMIBBoundaryGroup.setDescription("A collection of objects to support management of scoped multicast address boundaries.")

ipMRouteMIBPktsOutGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 83, 2, 2, 4)
)
ipMRouteMIBPktsOutGroup.setObjects(
    ("IPMROUTE-STD-MIB", "ipMRouteNextHopPkts")
)
if mibBuilder.loadTexts:
    ipMRouteMIBPktsOutGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteMIBPktsOutGroup.setDescription("A collection of objects to support management of packet counters for each outgoing interface entry of a route.")

ipMRouteMIBHCInterfaceGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 83, 2, 2, 5)
)
ipMRouteMIBHCInterfaceGroup.setObjects(
      *(("IPMROUTE-STD-MIB", "ipMRouteInterfaceHCInMcastOctets"),
        ("IPMROUTE-STD-MIB", "ipMRouteInterfaceHCOutMcastOctets"),
        ("IPMROUTE-STD-MIB", "ipMRouteHCOctets"))
)
if mibBuilder.loadTexts:
    ipMRouteMIBHCInterfaceGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteMIBHCInterfaceGroup.setDescription("A collection of objects providing information specific to high speed (greater than 20,000,000 bits/second) network interfaces.")

ipMRouteMIBRouteGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 83, 2, 2, 6)
)
ipMRouteMIBRouteGroup.setObjects(
      *(("IPMROUTE-STD-MIB", "ipMRouteRtProto"),
        ("IPMROUTE-STD-MIB", "ipMRouteRtAddress"),
        ("IPMROUTE-STD-MIB", "ipMRouteRtMask"),
        ("IPMROUTE-STD-MIB", "ipMRouteRtType"))
)
if mibBuilder.loadTexts:
    ipMRouteMIBRouteGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteMIBRouteGroup.setDescription("A collection of objects providing information on the relationship between multicast routing information, and the IP Forwarding Table.")

ipMRouteMIBPktsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 83, 2, 2, 7)
)
ipMRouteMIBPktsGroup.setObjects(
      *(("IPMROUTE-STD-MIB", "ipMRoutePkts"),
        ("IPMROUTE-STD-MIB", "ipMRouteDifferentInIfPackets"),
        ("IPMROUTE-STD-MIB", "ipMRouteOctets"))
)
if mibBuilder.loadTexts:
    ipMRouteMIBPktsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipMRouteMIBPktsGroup.setDescription("A collection of objects to support management of packet counters for each forwarding entry.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ipMRouteMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 83, 2, 1, 1)
)
ipMRouteMIBCompliance.setObjects(
      *(("IPMROUTE-STD-MIB", "ipMRouteMIBBasicGroup"),
        ("IPMROUTE-STD-MIB", "ipMRouteMIBRouteGroup"),
        ("IPMROUTE-STD-MIB", "ipMRouteMIBBoundaryGroup"),
        ("IPMROUTE-STD-MIB", "ipMRouteMIBHCInterfaceGroup"))
)
if mibBuilder.loadTexts:
    ipMRouteMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ipMRouteMIBCompliance.setDescription("The compliance statement for the IP Multicast MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "IPMROUTE-STD-MIB",
    **{"LanguageTag": LanguageTag,
       "ipMRouteStdMIB": ipMRouteStdMIB,
       "ipMRouteMIBObjects": ipMRouteMIBObjects,
       "ipMRoute": ipMRoute,
       "ipMRouteEnable": ipMRouteEnable,
       "ipMRouteTable": ipMRouteTable,
       "ipMRouteEntry": ipMRouteEntry,
       "ipMRouteGroup": ipMRouteGroup,
       "ipMRouteSource": ipMRouteSource,
       "ipMRouteSourceMask": ipMRouteSourceMask,
       "ipMRouteUpstreamNeighbor": ipMRouteUpstreamNeighbor,
       "ipMRouteInIfIndex": ipMRouteInIfIndex,
       "ipMRouteUpTime": ipMRouteUpTime,
       "ipMRouteExpiryTime": ipMRouteExpiryTime,
       "ipMRoutePkts": ipMRoutePkts,
       "ipMRouteDifferentInIfPackets": ipMRouteDifferentInIfPackets,
       "ipMRouteOctets": ipMRouteOctets,
       "ipMRouteProtocol": ipMRouteProtocol,
       "ipMRouteRtProto": ipMRouteRtProto,
       "ipMRouteRtAddress": ipMRouteRtAddress,
       "ipMRouteRtMask": ipMRouteRtMask,
       "ipMRouteRtType": ipMRouteRtType,
       "ipMRouteHCOctets": ipMRouteHCOctets,
       "ipMRouteNextHopTable": ipMRouteNextHopTable,
       "ipMRouteNextHopEntry": ipMRouteNextHopEntry,
       "ipMRouteNextHopGroup": ipMRouteNextHopGroup,
       "ipMRouteNextHopSource": ipMRouteNextHopSource,
       "ipMRouteNextHopSourceMask": ipMRouteNextHopSourceMask,
       "ipMRouteNextHopIfIndex": ipMRouteNextHopIfIndex,
       "ipMRouteNextHopAddress": ipMRouteNextHopAddress,
       "ipMRouteNextHopState": ipMRouteNextHopState,
       "ipMRouteNextHopUpTime": ipMRouteNextHopUpTime,
       "ipMRouteNextHopExpiryTime": ipMRouteNextHopExpiryTime,
       "ipMRouteNextHopClosestMemberHops": ipMRouteNextHopClosestMemberHops,
       "ipMRouteNextHopProtocol": ipMRouteNextHopProtocol,
       "ipMRouteNextHopPkts": ipMRouteNextHopPkts,
       "ipMRouteInterfaceTable": ipMRouteInterfaceTable,
       "ipMRouteInterfaceEntry": ipMRouteInterfaceEntry,
       "ipMRouteInterfaceIfIndex": ipMRouteInterfaceIfIndex,
       "ipMRouteInterfaceTtl": ipMRouteInterfaceTtl,
       "ipMRouteInterfaceProtocol": ipMRouteInterfaceProtocol,
       "ipMRouteInterfaceRateLimit": ipMRouteInterfaceRateLimit,
       "ipMRouteInterfaceInMcastOctets": ipMRouteInterfaceInMcastOctets,
       "ipMRouteInterfaceOutMcastOctets": ipMRouteInterfaceOutMcastOctets,
       "ipMRouteInterfaceHCInMcastOctets": ipMRouteInterfaceHCInMcastOctets,
       "ipMRouteInterfaceHCOutMcastOctets": ipMRouteInterfaceHCOutMcastOctets,
       "ipMRouteBoundaryTable": ipMRouteBoundaryTable,
       "ipMRouteBoundaryEntry": ipMRouteBoundaryEntry,
       "ipMRouteBoundaryIfIndex": ipMRouteBoundaryIfIndex,
       "ipMRouteBoundaryAddress": ipMRouteBoundaryAddress,
       "ipMRouteBoundaryAddressMask": ipMRouteBoundaryAddressMask,
       "ipMRouteBoundaryStatus": ipMRouteBoundaryStatus,
       "ipMRouteScopeNameTable": ipMRouteScopeNameTable,
       "ipMRouteScopeNameEntry": ipMRouteScopeNameEntry,
       "ipMRouteScopeNameAddress": ipMRouteScopeNameAddress,
       "ipMRouteScopeNameAddressMask": ipMRouteScopeNameAddressMask,
       "ipMRouteScopeNameLanguage": ipMRouteScopeNameLanguage,
       "ipMRouteScopeNameString": ipMRouteScopeNameString,
       "ipMRouteScopeNameDefault": ipMRouteScopeNameDefault,
       "ipMRouteScopeNameStatus": ipMRouteScopeNameStatus,
       "ipMRouteEntryCount": ipMRouteEntryCount,
       "ipMRouteMIBConformance": ipMRouteMIBConformance,
       "ipMRouteMIBCompliances": ipMRouteMIBCompliances,
       "ipMRouteMIBCompliance": ipMRouteMIBCompliance,
       "ipMRouteMIBGroups": ipMRouteMIBGroups,
       "ipMRouteMIBBasicGroup": ipMRouteMIBBasicGroup,
       "ipMRouteMIBHopCountGroup": ipMRouteMIBHopCountGroup,
       "ipMRouteMIBBoundaryGroup": ipMRouteMIBBoundaryGroup,
       "ipMRouteMIBPktsOutGroup": ipMRouteMIBPktsOutGroup,
       "ipMRouteMIBHCInterfaceGroup": ipMRouteMIBHCInterfaceGroup,
       "ipMRouteMIBRouteGroup": ipMRouteMIBRouteGroup,
       "ipMRouteMIBPktsGroup": ipMRouteMIBPktsGroup}
)
