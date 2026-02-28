# SNMP MIB module (PIM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\PIM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:33:25 2026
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

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

(ipMRouteGroup,
 ipMRouteNextHopAddress,
 ipMRouteNextHopGroup,
 ipMRouteNextHopIfIndex,
 ipMRouteNextHopSource,
 ipMRouteNextHopSourceMask,
 ipMRouteSource,
 ipMRouteSourceMask) = mibBuilder.importSymbols(
    "IPMROUTE-STD-MIB",
    "ipMRouteGroup",
    "ipMRouteNextHopAddress",
    "ipMRouteNextHopGroup",
    "ipMRouteNextHopIfIndex",
    "ipMRouteNextHopSource",
    "ipMRouteNextHopSourceMask",
    "ipMRouteSource",
    "ipMRouteSourceMask")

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
 experimental,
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
    "experimental",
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

pimMIB = ModuleIdentity(
    (1, 3, 6, 1, 3, 61)
)
if mibBuilder.loadTexts:
    pimMIB.setRevisions(
        ("2000-09-28 00:00",)
    )
if mibBuilder.loadTexts:
    pimMIB.setLastUpdated("200009280000Z")
if mibBuilder.loadTexts:
    pimMIB.setOrganization("IETF IDMR Working Group.")
if mibBuilder.loadTexts:
    pimMIB.setContactInfo(" Dave Thaler Microsoft Corporation One Microsoft Way Redmond, WA 98052-6399 US Phone: +1 425 703 8835 EMail: dthaler@microsoft.com")
if mibBuilder.loadTexts:
    pimMIB.setDescription("The MIB module for management of PIM routers.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_PimMIBObjects_ObjectIdentity = ObjectIdentity
pimMIBObjects = _PimMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 3, 61, 1)
)
_PimTraps_ObjectIdentity = ObjectIdentity
pimTraps = _PimTraps_ObjectIdentity(
    (1, 3, 6, 1, 3, 61, 1, 0)
)
_Pim_ObjectIdentity = ObjectIdentity
pim = _Pim_ObjectIdentity(
    (1, 3, 6, 1, 3, 61, 1, 1)
)
_PimJoinPruneInterval_Type = Integer32
_PimJoinPruneInterval_Object = MibScalar
pimJoinPruneInterval = _PimJoinPruneInterval_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 1),
    _PimJoinPruneInterval_Type()
)
pimJoinPruneInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pimJoinPruneInterval.setStatus("current")
if mibBuilder.loadTexts:
    pimJoinPruneInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    pimJoinPruneInterval.setDescription("The default interval at which periodic PIM-SM Join/Prune messages are to be sent.")
_PimInterfaceTable_Object = MibTable
pimInterfaceTable = _PimInterfaceTable_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 2)
)
if mibBuilder.loadTexts:
    pimInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    pimInterfaceTable.setDescription("The (conceptual) table listing the router's PIM interfaces. IGMP and PIM are enabled on all interfaces listed in this table.")
_PimInterfaceEntry_Object = MibTableRow
pimInterfaceEntry = _PimInterfaceEntry_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 2, 1)
)
pimInterfaceEntry.setIndexNames(
    (0, "PIM-MIB", "pimInterfaceIfIndex"),
)
if mibBuilder.loadTexts:
    pimInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    pimInterfaceEntry.setDescription("An entry (conceptual row) in the pimInterfaceTable.")
_PimInterfaceIfIndex_Type = InterfaceIndex
_PimInterfaceIfIndex_Object = MibTableColumn
pimInterfaceIfIndex = _PimInterfaceIfIndex_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 2, 1, 1),
    _PimInterfaceIfIndex_Type()
)
pimInterfaceIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pimInterfaceIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    pimInterfaceIfIndex.setDescription("The ifIndex value of this PIM interface.")
_PimInterfaceAddress_Type = IpAddress
_PimInterfaceAddress_Object = MibTableColumn
pimInterfaceAddress = _PimInterfaceAddress_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 2, 1, 2),
    _PimInterfaceAddress_Type()
)
pimInterfaceAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pimInterfaceAddress.setStatus("current")
if mibBuilder.loadTexts:
    pimInterfaceAddress.setDescription("The IP address of the PIM interface.")
_PimInterfaceNetMask_Type = IpAddress
_PimInterfaceNetMask_Object = MibTableColumn
pimInterfaceNetMask = _PimInterfaceNetMask_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 2, 1, 3),
    _PimInterfaceNetMask_Type()
)
pimInterfaceNetMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pimInterfaceNetMask.setStatus("current")
if mibBuilder.loadTexts:
    pimInterfaceNetMask.setDescription("The network mask for the IP address of the PIM interface.")


class _PimInterfaceMode_Type(Integer32):
    """Custom type pimInterfaceMode based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("dense", 1),
          ("sparse", 2),
          ("sparseDense", 3))
    )


_PimInterfaceMode_Type.__name__ = "Integer32"
_PimInterfaceMode_Object = MibTableColumn
pimInterfaceMode = _PimInterfaceMode_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 2, 1, 4),
    _PimInterfaceMode_Type()
)
pimInterfaceMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pimInterfaceMode.setStatus("current")
if mibBuilder.loadTexts:
    pimInterfaceMode.setDescription("The configured mode of this PIM interface. A value of sparseDense is only valid for PIMv1.")
_PimInterfaceDR_Type = IpAddress
_PimInterfaceDR_Object = MibTableColumn
pimInterfaceDR = _PimInterfaceDR_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 2, 1, 5),
    _PimInterfaceDR_Type()
)
pimInterfaceDR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pimInterfaceDR.setStatus("current")
if mibBuilder.loadTexts:
    pimInterfaceDR.setDescription("The Designated Router on this PIM interface. For point-to- point interfaces, this object has the value 0.0.0.0.")


class _PimInterfaceHelloInterval_Type(Integer32):
    """Custom type pimInterfaceHelloInterval based on Integer32"""
    defaultValue = 30


_PimInterfaceHelloInterval_Type.__name__ = "Integer32"
_PimInterfaceHelloInterval_Object = MibTableColumn
pimInterfaceHelloInterval = _PimInterfaceHelloInterval_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 2, 1, 6),
    _PimInterfaceHelloInterval_Type()
)
pimInterfaceHelloInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pimInterfaceHelloInterval.setStatus("current")
if mibBuilder.loadTexts:
    pimInterfaceHelloInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    pimInterfaceHelloInterval.setDescription("The frequency at which PIM Hello messages are transmitted on this interface.")
_PimInterfaceStatus_Type = RowStatus
_PimInterfaceStatus_Object = MibTableColumn
pimInterfaceStatus = _PimInterfaceStatus_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 2, 1, 7),
    _PimInterfaceStatus_Type()
)
pimInterfaceStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pimInterfaceStatus.setStatus("current")
if mibBuilder.loadTexts:
    pimInterfaceStatus.setDescription("The status of this entry. Creating the entry enables PIM on the interface; destroying the entry disables PIM on the interface.")
_PimInterfaceJoinPruneInterval_Type = Integer32
_PimInterfaceJoinPruneInterval_Object = MibTableColumn
pimInterfaceJoinPruneInterval = _PimInterfaceJoinPruneInterval_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 2, 1, 8),
    _PimInterfaceJoinPruneInterval_Type()
)
pimInterfaceJoinPruneInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pimInterfaceJoinPruneInterval.setStatus("current")
if mibBuilder.loadTexts:
    pimInterfaceJoinPruneInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    pimInterfaceJoinPruneInterval.setDescription("The frequency at which PIM Join/Prune messages are transmitted on this PIM interface. The default value of this object is the pimJoinPruneInterval.")


class _PimInterfaceCBSRPreference_Type(Integer32):
    """Custom type pimInterfaceCBSRPreference based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 255),
    )


_PimInterfaceCBSRPreference_Type.__name__ = "Integer32"
_PimInterfaceCBSRPreference_Object = MibTableColumn
pimInterfaceCBSRPreference = _PimInterfaceCBSRPreference_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 2, 1, 9),
    _PimInterfaceCBSRPreference_Type()
)
pimInterfaceCBSRPreference.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pimInterfaceCBSRPreference.setStatus("current")
if mibBuilder.loadTexts:
    pimInterfaceCBSRPreference.setDescription("The preference value for the local interface as a candidate bootstrap router. The value of -1 is used to indicate that the local interface is not a candidate BSR interface.")
_PimNeighborTable_Object = MibTable
pimNeighborTable = _PimNeighborTable_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 3)
)
if mibBuilder.loadTexts:
    pimNeighborTable.setStatus("current")
if mibBuilder.loadTexts:
    pimNeighborTable.setDescription("The (conceptual) table listing the router's PIM neighbors.")
_PimNeighborEntry_Object = MibTableRow
pimNeighborEntry = _PimNeighborEntry_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 3, 1)
)
pimNeighborEntry.setIndexNames(
    (0, "PIM-MIB", "pimNeighborAddress"),
)
if mibBuilder.loadTexts:
    pimNeighborEntry.setStatus("current")
if mibBuilder.loadTexts:
    pimNeighborEntry.setDescription("An entry (conceptual row) in the pimNeighborTable.")
_PimNeighborAddress_Type = IpAddress
_PimNeighborAddress_Object = MibTableColumn
pimNeighborAddress = _PimNeighborAddress_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 3, 1, 1),
    _PimNeighborAddress_Type()
)
pimNeighborAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pimNeighborAddress.setStatus("current")
if mibBuilder.loadTexts:
    pimNeighborAddress.setDescription("The IP address of the PIM neighbor for which this entry contains information.")
_PimNeighborIfIndex_Type = InterfaceIndex
_PimNeighborIfIndex_Object = MibTableColumn
pimNeighborIfIndex = _PimNeighborIfIndex_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 3, 1, 2),
    _PimNeighborIfIndex_Type()
)
pimNeighborIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pimNeighborIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    pimNeighborIfIndex.setDescription("The value of ifIndex for the interface used to reach this PIM neighbor.")
_PimNeighborUpTime_Type = TimeTicks
_PimNeighborUpTime_Object = MibTableColumn
pimNeighborUpTime = _PimNeighborUpTime_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 3, 1, 3),
    _PimNeighborUpTime_Type()
)
pimNeighborUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pimNeighborUpTime.setStatus("current")
if mibBuilder.loadTexts:
    pimNeighborUpTime.setDescription("The time since this PIM neighbor (last) became a neighbor of the local router.")
_PimNeighborExpiryTime_Type = TimeTicks
_PimNeighborExpiryTime_Object = MibTableColumn
pimNeighborExpiryTime = _PimNeighborExpiryTime_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 3, 1, 4),
    _PimNeighborExpiryTime_Type()
)
pimNeighborExpiryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pimNeighborExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    pimNeighborExpiryTime.setDescription("The minimum time remaining before this PIM neighbor will be aged out.")


class _PimNeighborMode_Type(Integer32):
    """Custom type pimNeighborMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("dense", 1),
          ("sparse", 2))
    )


_PimNeighborMode_Type.__name__ = "Integer32"
_PimNeighborMode_Object = MibTableColumn
pimNeighborMode = _PimNeighborMode_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 3, 1, 5),
    _PimNeighborMode_Type()
)
pimNeighborMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pimNeighborMode.setStatus("deprecated")
if mibBuilder.loadTexts:
    pimNeighborMode.setDescription("The active PIM mode of this neighbor. This object is deprecated for PIMv2 routers since all neighbors on the interface must be either dense or sparse as determined by the protocol running on the interface.")
_PimIpMRouteTable_Object = MibTable
pimIpMRouteTable = _PimIpMRouteTable_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 4)
)
if mibBuilder.loadTexts:
    pimIpMRouteTable.setStatus("current")
if mibBuilder.loadTexts:
    pimIpMRouteTable.setDescription("The (conceptual) table listing PIM-specific information on a subset of the rows of the ipMRouteTable defined in the IP Multicast MIB.")
_PimIpMRouteEntry_Object = MibTableRow
pimIpMRouteEntry = _PimIpMRouteEntry_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 4, 1)
)
pimIpMRouteEntry.setIndexNames(
    (0, "IPMROUTE-STD-MIB", "ipMRouteGroup"),
    (0, "IPMROUTE-STD-MIB", "ipMRouteSource"),
    (0, "IPMROUTE-STD-MIB", "ipMRouteSourceMask"),
)
if mibBuilder.loadTexts:
    pimIpMRouteEntry.setStatus("current")
if mibBuilder.loadTexts:
    pimIpMRouteEntry.setDescription("An entry (conceptual row) in the pimIpMRouteTable. There is one entry per entry in the ipMRouteTable whose incoming interface is running PIM.")
_PimIpMRouteUpstreamAssertTimer_Type = TimeTicks
_PimIpMRouteUpstreamAssertTimer_Object = MibTableColumn
pimIpMRouteUpstreamAssertTimer = _PimIpMRouteUpstreamAssertTimer_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 4, 1, 1),
    _PimIpMRouteUpstreamAssertTimer_Type()
)
pimIpMRouteUpstreamAssertTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pimIpMRouteUpstreamAssertTimer.setStatus("current")
if mibBuilder.loadTexts:
    pimIpMRouteUpstreamAssertTimer.setDescription("The time remaining before the router changes its upstream neighbor back to its RPF neighbor. This timer is called the Assert timer in the PIM Sparse and Dense mode specification. A value of 0 indicates that no Assert has changed the upstream neighbor away from the RPF neighbor.")
_PimIpMRouteAssertMetric_Type = Integer32
_PimIpMRouteAssertMetric_Object = MibTableColumn
pimIpMRouteAssertMetric = _PimIpMRouteAssertMetric_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 4, 1, 2),
    _PimIpMRouteAssertMetric_Type()
)
pimIpMRouteAssertMetric.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pimIpMRouteAssertMetric.setStatus("current")
if mibBuilder.loadTexts:
    pimIpMRouteAssertMetric.setDescription("The metric advertised by the assert winner on the upstream interface, or 0 if no such assert is in received.")
_PimIpMRouteAssertMetricPref_Type = Integer32
_PimIpMRouteAssertMetricPref_Object = MibTableColumn
pimIpMRouteAssertMetricPref = _PimIpMRouteAssertMetricPref_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 4, 1, 3),
    _PimIpMRouteAssertMetricPref_Type()
)
pimIpMRouteAssertMetricPref.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pimIpMRouteAssertMetricPref.setStatus("current")
if mibBuilder.loadTexts:
    pimIpMRouteAssertMetricPref.setDescription("The preference advertised by the assert winner on the upstream interface, or 0 if no such assert is in effect.")
_PimIpMRouteAssertRPTBit_Type = TruthValue
_PimIpMRouteAssertRPTBit_Object = MibTableColumn
pimIpMRouteAssertRPTBit = _PimIpMRouteAssertRPTBit_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 4, 1, 4),
    _PimIpMRouteAssertRPTBit_Type()
)
pimIpMRouteAssertRPTBit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pimIpMRouteAssertRPTBit.setStatus("current")
if mibBuilder.loadTexts:
    pimIpMRouteAssertRPTBit.setDescription("The value of the RPT-bit advertised by the assert winner on the upstream interface, or false if no such assert is in effect.")


class _PimIpMRouteFlags_Type(OctetString):
    """Custom type pimIpMRouteFlags based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 1),
    )
    fixed_length = 1


_PimIpMRouteFlags_Type.__name__ = "OctetString"
_PimIpMRouteFlags_Object = MibTableColumn
pimIpMRouteFlags = _PimIpMRouteFlags_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 4, 1, 5),
    _PimIpMRouteFlags_Type()
)
pimIpMRouteFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pimIpMRouteFlags.setStatus("current")
if mibBuilder.loadTexts:
    pimIpMRouteFlags.setDescription("This object describes PIM-specific flags related to a multicast state entry. See the PIM Sparse Mode specification for the meaning of the RPT and SPT bits.")
_PimRPTable_Object = MibTable
pimRPTable = _PimRPTable_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 5)
)
if mibBuilder.loadTexts:
    pimRPTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    pimRPTable.setDescription("The (conceptual) table listing PIM version 1 information for the Rendezvous Points (RPs) for IP multicast groups. This table is deprecated since its function is replaced by the pimRPSetTable for PIM version 2.")
_PimRPEntry_Object = MibTableRow
pimRPEntry = _PimRPEntry_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 5, 1)
)
pimRPEntry.setIndexNames(
    (0, "PIM-MIB", "pimRPGroupAddress"),
    (0, "PIM-MIB", "pimRPAddress"),
)
if mibBuilder.loadTexts:
    pimRPEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    pimRPEntry.setDescription("An entry (conceptual row) in the pimRPTable. There is one entry per RP address for each IP multicast group.")
_PimRPGroupAddress_Type = IpAddress
_PimRPGroupAddress_Object = MibTableColumn
pimRPGroupAddress = _PimRPGroupAddress_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 5, 1, 1),
    _PimRPGroupAddress_Type()
)
pimRPGroupAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pimRPGroupAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    pimRPGroupAddress.setDescription("The IP multicast group address for which this entry contains information about an RP.")
_PimRPAddress_Type = IpAddress
_PimRPAddress_Object = MibTableColumn
pimRPAddress = _PimRPAddress_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 5, 1, 2),
    _PimRPAddress_Type()
)
pimRPAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pimRPAddress.setStatus("deprecated")
if mibBuilder.loadTexts:
    pimRPAddress.setDescription("The unicast address of the RP.")


class _PimRPState_Type(Integer32):
    """Custom type pimRPState based on Integer32"""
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


_PimRPState_Type.__name__ = "Integer32"
_PimRPState_Object = MibTableColumn
pimRPState = _PimRPState_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 5, 1, 3),
    _PimRPState_Type()
)
pimRPState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pimRPState.setStatus("deprecated")
if mibBuilder.loadTexts:
    pimRPState.setDescription("The state of the RP.")
_PimRPStateTimer_Type = TimeTicks
_PimRPStateTimer_Object = MibTableColumn
pimRPStateTimer = _PimRPStateTimer_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 5, 1, 4),
    _PimRPStateTimer_Type()
)
pimRPStateTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pimRPStateTimer.setStatus("deprecated")
if mibBuilder.loadTexts:
    pimRPStateTimer.setDescription("The minimum time remaining before the next state change. When pimRPState is up, this is the minimum time which must expire until it can be declared down. When pimRPState is down, this is the time until it will be declared up (in order to retry).")
_PimRPLastChange_Type = TimeTicks
_PimRPLastChange_Object = MibTableColumn
pimRPLastChange = _PimRPLastChange_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 5, 1, 5),
    _PimRPLastChange_Type()
)
pimRPLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pimRPLastChange.setStatus("deprecated")
if mibBuilder.loadTexts:
    pimRPLastChange.setDescription("The value of sysUpTime at the time when the corresponding instance of pimRPState last changed its value.")
_PimRPRowStatus_Type = RowStatus
_PimRPRowStatus_Object = MibTableColumn
pimRPRowStatus = _PimRPRowStatus_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 5, 1, 6),
    _PimRPRowStatus_Type()
)
pimRPRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pimRPRowStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    pimRPRowStatus.setDescription("The status of this row, by which new entries may be created, or old entries deleted from this table.")
_PimRPSetTable_Object = MibTable
pimRPSetTable = _PimRPSetTable_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 6)
)
if mibBuilder.loadTexts:
    pimRPSetTable.setStatus("current")
if mibBuilder.loadTexts:
    pimRPSetTable.setDescription("The (conceptual) table listing PIM information for candidate Rendezvous Points (RPs) for IP multicast groups. When the local router is the BSR, this information is obtained from received Candidate-RP-Advertisements. When the local router is not the BSR, this information is obtained from received RP-Set messages.")
_PimRPSetEntry_Object = MibTableRow
pimRPSetEntry = _PimRPSetEntry_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 6, 1)
)
pimRPSetEntry.setIndexNames(
    (0, "PIM-MIB", "pimRPSetComponent"),
    (0, "PIM-MIB", "pimRPSetGroupAddress"),
    (0, "PIM-MIB", "pimRPSetGroupMask"),
    (0, "PIM-MIB", "pimRPSetAddress"),
)
if mibBuilder.loadTexts:
    pimRPSetEntry.setStatus("current")
if mibBuilder.loadTexts:
    pimRPSetEntry.setDescription("An entry (conceptual row) in the pimRPSetTable.")
_PimRPSetGroupAddress_Type = IpAddress
_PimRPSetGroupAddress_Object = MibTableColumn
pimRPSetGroupAddress = _PimRPSetGroupAddress_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 6, 1, 1),
    _PimRPSetGroupAddress_Type()
)
pimRPSetGroupAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pimRPSetGroupAddress.setStatus("current")
if mibBuilder.loadTexts:
    pimRPSetGroupAddress.setDescription("The IP multicast group address which, when combined with pimRPSetGroupMask, gives the group prefix for which this entry contains information about the Candidate-RP.")
_PimRPSetGroupMask_Type = IpAddress
_PimRPSetGroupMask_Object = MibTableColumn
pimRPSetGroupMask = _PimRPSetGroupMask_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 6, 1, 2),
    _PimRPSetGroupMask_Type()
)
pimRPSetGroupMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pimRPSetGroupMask.setStatus("current")
if mibBuilder.loadTexts:
    pimRPSetGroupMask.setDescription("The multicast group address mask which, when combined with pimRPSetGroupAddress, gives the group prefix for which this entry contains information about the Candidate-RP.")
_PimRPSetAddress_Type = IpAddress
_PimRPSetAddress_Object = MibTableColumn
pimRPSetAddress = _PimRPSetAddress_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 6, 1, 3),
    _PimRPSetAddress_Type()
)
pimRPSetAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pimRPSetAddress.setStatus("current")
if mibBuilder.loadTexts:
    pimRPSetAddress.setDescription("The IP address of the Candidate-RP.")


class _PimRPSetHoldTime_Type(Integer32):
    """Custom type pimRPSetHoldTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_PimRPSetHoldTime_Type.__name__ = "Integer32"
_PimRPSetHoldTime_Object = MibTableColumn
pimRPSetHoldTime = _PimRPSetHoldTime_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 6, 1, 4),
    _PimRPSetHoldTime_Type()
)
pimRPSetHoldTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pimRPSetHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    pimRPSetHoldTime.setUnits("seconds")
if mibBuilder.loadTexts:
    pimRPSetHoldTime.setDescription("The holdtime of a Candidate-RP. If the local router is not the BSR, this value is 0.")
_PimRPSetExpiryTime_Type = TimeTicks
_PimRPSetExpiryTime_Object = MibTableColumn
pimRPSetExpiryTime = _PimRPSetExpiryTime_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 6, 1, 5),
    _PimRPSetExpiryTime_Type()
)
pimRPSetExpiryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pimRPSetExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    pimRPSetExpiryTime.setDescription("The minimum time remaining before the Candidate-RP will be declared down. If the local router is not the BSR, this value is 0.")


class _PimRPSetComponent_Type(Integer32):
    """Custom type pimRPSetComponent based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_PimRPSetComponent_Type.__name__ = "Integer32"
_PimRPSetComponent_Object = MibTableColumn
pimRPSetComponent = _PimRPSetComponent_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 6, 1, 6),
    _PimRPSetComponent_Type()
)
pimRPSetComponent.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pimRPSetComponent.setStatus("current")
if mibBuilder.loadTexts:
    pimRPSetComponent.setDescription(" A number uniquely identifying the component. Each protocol instance connected to a separate domain should have a different index value.")
_PimIpMRouteNextHopTable_Object = MibTable
pimIpMRouteNextHopTable = _PimIpMRouteNextHopTable_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 7)
)
if mibBuilder.loadTexts:
    pimIpMRouteNextHopTable.setStatus("current")
if mibBuilder.loadTexts:
    pimIpMRouteNextHopTable.setDescription("The (conceptual) table listing PIM-specific information on a subset of the rows of the ipMRouteNextHopTable defined in the IP Multicast MIB.")
_PimIpMRouteNextHopEntry_Object = MibTableRow
pimIpMRouteNextHopEntry = _PimIpMRouteNextHopEntry_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 7, 1)
)
pimIpMRouteNextHopEntry.setIndexNames(
    (0, "IPMROUTE-STD-MIB", "ipMRouteNextHopGroup"),
    (0, "IPMROUTE-STD-MIB", "ipMRouteNextHopSource"),
    (0, "IPMROUTE-STD-MIB", "ipMRouteNextHopSourceMask"),
    (0, "IPMROUTE-STD-MIB", "ipMRouteNextHopIfIndex"),
    (0, "IPMROUTE-STD-MIB", "ipMRouteNextHopAddress"),
)
if mibBuilder.loadTexts:
    pimIpMRouteNextHopEntry.setStatus("current")
if mibBuilder.loadTexts:
    pimIpMRouteNextHopEntry.setDescription("An entry (conceptual row) in the pimIpMRouteNextHopTable. There is one entry per entry in the ipMRouteNextHopTable whose interface is running PIM and whose ipMRouteNextHopState is pruned(1).")


class _PimIpMRouteNextHopPruneReason_Type(Integer32):
    """Custom type pimIpMRouteNextHopPruneReason based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("prune", 2),
          ("assert", 3))
    )


_PimIpMRouteNextHopPruneReason_Type.__name__ = "Integer32"
_PimIpMRouteNextHopPruneReason_Object = MibTableColumn
pimIpMRouteNextHopPruneReason = _PimIpMRouteNextHopPruneReason_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 7, 1, 2),
    _PimIpMRouteNextHopPruneReason_Type()
)
pimIpMRouteNextHopPruneReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pimIpMRouteNextHopPruneReason.setStatus("current")
if mibBuilder.loadTexts:
    pimIpMRouteNextHopPruneReason.setDescription("This object indicates why the downstream interface was pruned, whether in response to a PIM prune message or due to PIM Assert processing.")
_PimCandidateRPTable_Object = MibTable
pimCandidateRPTable = _PimCandidateRPTable_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 11)
)
if mibBuilder.loadTexts:
    pimCandidateRPTable.setStatus("current")
if mibBuilder.loadTexts:
    pimCandidateRPTable.setDescription("The (conceptual) table listing the IP multicast groups for which the local router is to advertise itself as a Candidate-RP when the value of pimComponentCRPHoldTime is non-zero. If this table is empty, then the local router will advertise itself as a Candidate-RP for all groups (providing the value of pimComponentCRPHoldTime is non- zero).")
_PimCandidateRPEntry_Object = MibTableRow
pimCandidateRPEntry = _PimCandidateRPEntry_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 11, 1)
)
pimCandidateRPEntry.setIndexNames(
    (0, "PIM-MIB", "pimCandidateRPGroupAddress"),
    (0, "PIM-MIB", "pimCandidateRPGroupMask"),
)
if mibBuilder.loadTexts:
    pimCandidateRPEntry.setStatus("current")
if mibBuilder.loadTexts:
    pimCandidateRPEntry.setDescription("An entry (conceptual row) in the pimCandidateRPTable.")
_PimCandidateRPGroupAddress_Type = IpAddress
_PimCandidateRPGroupAddress_Object = MibTableColumn
pimCandidateRPGroupAddress = _PimCandidateRPGroupAddress_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 11, 1, 1),
    _PimCandidateRPGroupAddress_Type()
)
pimCandidateRPGroupAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pimCandidateRPGroupAddress.setStatus("current")
if mibBuilder.loadTexts:
    pimCandidateRPGroupAddress.setDescription("The IP multicast group address which, when combined with pimCandidateRPGroupMask, identifies a group prefix for which the local router will advertise itself as a Candidate-RP.")
_PimCandidateRPGroupMask_Type = IpAddress
_PimCandidateRPGroupMask_Object = MibTableColumn
pimCandidateRPGroupMask = _PimCandidateRPGroupMask_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 11, 1, 2),
    _PimCandidateRPGroupMask_Type()
)
pimCandidateRPGroupMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pimCandidateRPGroupMask.setStatus("current")
if mibBuilder.loadTexts:
    pimCandidateRPGroupMask.setDescription("The multicast group address mask which, when combined with pimCandidateRPGroupMask, identifies a group prefix for which the local router will advertise itself as a Candidate-RP.")
_PimCandidateRPAddress_Type = IpAddress
_PimCandidateRPAddress_Object = MibTableColumn
pimCandidateRPAddress = _PimCandidateRPAddress_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 11, 1, 3),
    _PimCandidateRPAddress_Type()
)
pimCandidateRPAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pimCandidateRPAddress.setStatus("current")
if mibBuilder.loadTexts:
    pimCandidateRPAddress.setDescription("The (unicast) address of the interface which will be advertised as a Candidate-RP.")
_PimCandidateRPRowStatus_Type = RowStatus
_PimCandidateRPRowStatus_Object = MibTableColumn
pimCandidateRPRowStatus = _PimCandidateRPRowStatus_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 11, 1, 4),
    _PimCandidateRPRowStatus_Type()
)
pimCandidateRPRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pimCandidateRPRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    pimCandidateRPRowStatus.setDescription("The status of this row, by which new entries may be created, or old entries deleted from this table.")
_PimComponentTable_Object = MibTable
pimComponentTable = _PimComponentTable_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 12)
)
if mibBuilder.loadTexts:
    pimComponentTable.setStatus("current")
if mibBuilder.loadTexts:
    pimComponentTable.setDescription("The (conceptual) table containing objects specific to a PIM domain. One row exists for each domain to which the router is connected. A PIM-SM domain is defined as an area of the network over which Bootstrap messages are forwarded. Typically, a PIM-SM router will be a member of exactly one domain. This table also supports, however, routers which may form a border between two PIM-SM domains and do not forward Bootstrap messages between them.")
_PimComponentEntry_Object = MibTableRow
pimComponentEntry = _PimComponentEntry_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 12, 1)
)
pimComponentEntry.setIndexNames(
    (0, "PIM-MIB", "pimComponentIndex"),
)
if mibBuilder.loadTexts:
    pimComponentEntry.setStatus("current")
if mibBuilder.loadTexts:
    pimComponentEntry.setDescription("An entry (conceptual row) in the pimComponentTable.")


class _PimComponentIndex_Type(Integer32):
    """Custom type pimComponentIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_PimComponentIndex_Type.__name__ = "Integer32"
_PimComponentIndex_Object = MibTableColumn
pimComponentIndex = _PimComponentIndex_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 12, 1, 1),
    _PimComponentIndex_Type()
)
pimComponentIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pimComponentIndex.setStatus("current")
if mibBuilder.loadTexts:
    pimComponentIndex.setDescription("A number uniquely identifying the component. Each protocol instance connected to a separate domain should have a different index value. Routers that only support membership in a single PIM-SM domain should use a pimComponentIndex value of 1.")
_PimComponentBSRAddress_Type = IpAddress
_PimComponentBSRAddress_Object = MibTableColumn
pimComponentBSRAddress = _PimComponentBSRAddress_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 12, 1, 2),
    _PimComponentBSRAddress_Type()
)
pimComponentBSRAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pimComponentBSRAddress.setStatus("current")
if mibBuilder.loadTexts:
    pimComponentBSRAddress.setDescription("The IP address of the bootstrap router (BSR) for the local PIM region.")
_PimComponentBSRExpiryTime_Type = TimeTicks
_PimComponentBSRExpiryTime_Object = MibTableColumn
pimComponentBSRExpiryTime = _PimComponentBSRExpiryTime_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 12, 1, 3),
    _PimComponentBSRExpiryTime_Type()
)
pimComponentBSRExpiryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pimComponentBSRExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    pimComponentBSRExpiryTime.setDescription("The minimum time remaining before the bootstrap router in the local domain will be declared down. For candidate BSRs, this is the time until the component sends an RP-Set message. For other routers, this is the time until it may accept an RP-Set message from a lower candidate BSR.")


class _PimComponentCRPHoldTime_Type(Integer32):
    """Custom type pimComponentCRPHoldTime based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_PimComponentCRPHoldTime_Type.__name__ = "Integer32"
_PimComponentCRPHoldTime_Object = MibTableColumn
pimComponentCRPHoldTime = _PimComponentCRPHoldTime_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 12, 1, 4),
    _PimComponentCRPHoldTime_Type()
)
pimComponentCRPHoldTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pimComponentCRPHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    pimComponentCRPHoldTime.setUnits("seconds")
if mibBuilder.loadTexts:
    pimComponentCRPHoldTime.setDescription("The holdtime of the component when it is a candidate RP in the local domain. The value of 0 is used to indicate that the local system is not a Candidate-RP.")
_PimComponentStatus_Type = RowStatus
_PimComponentStatus_Object = MibTableColumn
pimComponentStatus = _PimComponentStatus_Object(
    (1, 3, 6, 1, 3, 61, 1, 1, 12, 1, 5),
    _PimComponentStatus_Type()
)
pimComponentStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    pimComponentStatus.setStatus("current")
if mibBuilder.loadTexts:
    pimComponentStatus.setDescription("The status of this entry. Creating the entry creates another protocol instance; destroying the entry disables a protocol instance.")
_PimMIBConformance_ObjectIdentity = ObjectIdentity
pimMIBConformance = _PimMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 3, 61, 2)
)
_PimMIBCompliances_ObjectIdentity = ObjectIdentity
pimMIBCompliances = _PimMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 3, 61, 2, 1)
)
_PimMIBGroups_ObjectIdentity = ObjectIdentity
pimMIBGroups = _PimMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 3, 61, 2, 2)
)

# Managed Objects groups

pimV2MIBGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 61, 2, 2, 2)
)
pimV2MIBGroup.setObjects(
      *(("PIM-MIB", "pimJoinPruneInterval"),
        ("PIM-MIB", "pimNeighborIfIndex"),
        ("PIM-MIB", "pimNeighborUpTime"),
        ("PIM-MIB", "pimNeighborExpiryTime"),
        ("PIM-MIB", "pimInterfaceAddress"),
        ("PIM-MIB", "pimInterfaceNetMask"),
        ("PIM-MIB", "pimInterfaceDR"),
        ("PIM-MIB", "pimInterfaceHelloInterval"),
        ("PIM-MIB", "pimInterfaceStatus"),
        ("PIM-MIB", "pimInterfaceJoinPruneInterval"),
        ("PIM-MIB", "pimInterfaceCBSRPreference"),
        ("PIM-MIB", "pimInterfaceMode"),
        ("PIM-MIB", "pimRPSetHoldTime"),
        ("PIM-MIB", "pimRPSetExpiryTime"),
        ("PIM-MIB", "pimComponentBSRAddress"),
        ("PIM-MIB", "pimComponentBSRExpiryTime"),
        ("PIM-MIB", "pimComponentCRPHoldTime"),
        ("PIM-MIB", "pimComponentStatus"),
        ("PIM-MIB", "pimIpMRouteFlags"),
        ("PIM-MIB", "pimIpMRouteUpstreamAssertTimer"))
)
if mibBuilder.loadTexts:
    pimV2MIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    pimV2MIBGroup.setDescription("A collection of objects to support management of PIM Sparse Mode (version 2) routers.")

pimV2CandidateRPMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 61, 2, 2, 3)
)
pimV2CandidateRPMIBGroup.setObjects(
      *(("PIM-MIB", "pimCandidateRPAddress"),
        ("PIM-MIB", "pimCandidateRPRowStatus"))
)
if mibBuilder.loadTexts:
    pimV2CandidateRPMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    pimV2CandidateRPMIBGroup.setDescription("A collection of objects to support configuration of which groups a router is to advertise itself as a Candidate-RP.")

pimV1MIBGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 61, 2, 2, 4)
)
pimV1MIBGroup.setObjects(
      *(("PIM-MIB", "pimJoinPruneInterval"),
        ("PIM-MIB", "pimNeighborIfIndex"),
        ("PIM-MIB", "pimNeighborUpTime"),
        ("PIM-MIB", "pimNeighborExpiryTime"),
        ("PIM-MIB", "pimNeighborMode"),
        ("PIM-MIB", "pimInterfaceAddress"),
        ("PIM-MIB", "pimInterfaceNetMask"),
        ("PIM-MIB", "pimInterfaceJoinPruneInterval"),
        ("PIM-MIB", "pimInterfaceStatus"),
        ("PIM-MIB", "pimInterfaceMode"),
        ("PIM-MIB", "pimInterfaceDR"),
        ("PIM-MIB", "pimInterfaceHelloInterval"),
        ("PIM-MIB", "pimRPState"),
        ("PIM-MIB", "pimRPStateTimer"),
        ("PIM-MIB", "pimRPLastChange"),
        ("PIM-MIB", "pimRPRowStatus"))
)
if mibBuilder.loadTexts:
    pimV1MIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    pimV1MIBGroup.setDescription("A collection of objects to support management of PIM (version 1) routers.")

pimDenseV2MIBGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 61, 2, 2, 5)
)
pimDenseV2MIBGroup.setObjects(
      *(("PIM-MIB", "pimNeighborIfIndex"),
        ("PIM-MIB", "pimNeighborUpTime"),
        ("PIM-MIB", "pimNeighborExpiryTime"),
        ("PIM-MIB", "pimInterfaceAddress"),
        ("PIM-MIB", "pimInterfaceNetMask"),
        ("PIM-MIB", "pimInterfaceDR"),
        ("PIM-MIB", "pimInterfaceHelloInterval"),
        ("PIM-MIB", "pimInterfaceStatus"),
        ("PIM-MIB", "pimInterfaceMode"))
)
if mibBuilder.loadTexts:
    pimDenseV2MIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    pimDenseV2MIBGroup.setDescription("A collection of objects to support management of PIM Dense Mode (version 2) routers.")

pimNextHopGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 61, 2, 2, 6)
)
pimNextHopGroup.setObjects(
    ("PIM-MIB", "pimIpMRouteNextHopPruneReason")
)
if mibBuilder.loadTexts:
    pimNextHopGroup.setStatus("current")
if mibBuilder.loadTexts:
    pimNextHopGroup.setDescription("A collection of optional objects to provide per-next hop information for diagnostic purposes. Supporting this group may add a large number of instances to a tree walk, but the information in this group can be extremely useful in tracking down multicast connectivity problems.")

pimAssertGroup = ObjectGroup(
    (1, 3, 6, 1, 3, 61, 2, 2, 7)
)
pimAssertGroup.setObjects(
      *(("PIM-MIB", "pimIpMRouteAssertMetric"),
        ("PIM-MIB", "pimIpMRouteAssertMetricPref"),
        ("PIM-MIB", "pimIpMRouteAssertRPTBit"))
)
if mibBuilder.loadTexts:
    pimAssertGroup.setStatus("current")
if mibBuilder.loadTexts:
    pimAssertGroup.setDescription("A collection of optional objects to provide extra information about the assert election process. There is no protocol reason to keep such information, but some implementations may already keep this information and make it available. These objects can also be very useful in debugging connectivity or duplicate packet problems, especially if the assert winner does not support the PIM and IP Multicast MIBs.")


# Notification objects

pimNeighborLoss = NotificationType(
    (1, 3, 6, 1, 3, 61, 1, 0, 1)
)
pimNeighborLoss.setObjects(
    ("PIM-MIB", "pimNeighborIfIndex")
)
if mibBuilder.loadTexts:
    pimNeighborLoss.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    pimNeighborLoss.setDescription("A pimNeighborLoss trap signifies the loss of an adjacency with a neighbor. This trap should be generated when the neighbor timer expires, and the router has no other neighbors on the same interface with a lower IP address than itself.")


# Notifications groups


# Agent capabilities


# Module compliance

pimV1MIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 3, 61, 2, 1, 1)
)
pimV1MIBCompliance.setObjects(
    ("PIM-MIB", "pimV1MIBGroup")
)
if mibBuilder.loadTexts:
    pimV1MIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    pimV1MIBCompliance.setDescription("The compliance statement for routers running PIMv1 and implementing the PIM MIB.")

pimSparseV2MIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 3, 61, 2, 1, 2)
)
pimSparseV2MIBCompliance.setObjects(
      *(("PIM-MIB", "pimV2MIBGroup"),
        ("PIM-MIB", "pimV2CandidateRPMIBGroup"))
)
if mibBuilder.loadTexts:
    pimSparseV2MIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    pimSparseV2MIBCompliance.setDescription("The compliance statement for routers running PIM Sparse Mode and implementing the PIM MIB.")

pimDenseV2MIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 3, 61, 2, 1, 3)
)
pimDenseV2MIBCompliance.setObjects(
    ("PIM-MIB", "pimDenseV2MIBGroup")
)
if mibBuilder.loadTexts:
    pimDenseV2MIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    pimDenseV2MIBCompliance.setDescription("The compliance statement for routers running PIM Dense Mode and implementing the PIM MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "PIM-MIB",
    **{"pimMIB": pimMIB,
       "pimMIBObjects": pimMIBObjects,
       "pimTraps": pimTraps,
       "pimNeighborLoss": pimNeighborLoss,
       "pim": pim,
       "pimJoinPruneInterval": pimJoinPruneInterval,
       "pimInterfaceTable": pimInterfaceTable,
       "pimInterfaceEntry": pimInterfaceEntry,
       "pimInterfaceIfIndex": pimInterfaceIfIndex,
       "pimInterfaceAddress": pimInterfaceAddress,
       "pimInterfaceNetMask": pimInterfaceNetMask,
       "pimInterfaceMode": pimInterfaceMode,
       "pimInterfaceDR": pimInterfaceDR,
       "pimInterfaceHelloInterval": pimInterfaceHelloInterval,
       "pimInterfaceStatus": pimInterfaceStatus,
       "pimInterfaceJoinPruneInterval": pimInterfaceJoinPruneInterval,
       "pimInterfaceCBSRPreference": pimInterfaceCBSRPreference,
       "pimNeighborTable": pimNeighborTable,
       "pimNeighborEntry": pimNeighborEntry,
       "pimNeighborAddress": pimNeighborAddress,
       "pimNeighborIfIndex": pimNeighborIfIndex,
       "pimNeighborUpTime": pimNeighborUpTime,
       "pimNeighborExpiryTime": pimNeighborExpiryTime,
       "pimNeighborMode": pimNeighborMode,
       "pimIpMRouteTable": pimIpMRouteTable,
       "pimIpMRouteEntry": pimIpMRouteEntry,
       "pimIpMRouteUpstreamAssertTimer": pimIpMRouteUpstreamAssertTimer,
       "pimIpMRouteAssertMetric": pimIpMRouteAssertMetric,
       "pimIpMRouteAssertMetricPref": pimIpMRouteAssertMetricPref,
       "pimIpMRouteAssertRPTBit": pimIpMRouteAssertRPTBit,
       "pimIpMRouteFlags": pimIpMRouteFlags,
       "pimRPTable": pimRPTable,
       "pimRPEntry": pimRPEntry,
       "pimRPGroupAddress": pimRPGroupAddress,
       "pimRPAddress": pimRPAddress,
       "pimRPState": pimRPState,
       "pimRPStateTimer": pimRPStateTimer,
       "pimRPLastChange": pimRPLastChange,
       "pimRPRowStatus": pimRPRowStatus,
       "pimRPSetTable": pimRPSetTable,
       "pimRPSetEntry": pimRPSetEntry,
       "pimRPSetGroupAddress": pimRPSetGroupAddress,
       "pimRPSetGroupMask": pimRPSetGroupMask,
       "pimRPSetAddress": pimRPSetAddress,
       "pimRPSetHoldTime": pimRPSetHoldTime,
       "pimRPSetExpiryTime": pimRPSetExpiryTime,
       "pimRPSetComponent": pimRPSetComponent,
       "pimIpMRouteNextHopTable": pimIpMRouteNextHopTable,
       "pimIpMRouteNextHopEntry": pimIpMRouteNextHopEntry,
       "pimIpMRouteNextHopPruneReason": pimIpMRouteNextHopPruneReason,
       "pimCandidateRPTable": pimCandidateRPTable,
       "pimCandidateRPEntry": pimCandidateRPEntry,
       "pimCandidateRPGroupAddress": pimCandidateRPGroupAddress,
       "pimCandidateRPGroupMask": pimCandidateRPGroupMask,
       "pimCandidateRPAddress": pimCandidateRPAddress,
       "pimCandidateRPRowStatus": pimCandidateRPRowStatus,
       "pimComponentTable": pimComponentTable,
       "pimComponentEntry": pimComponentEntry,
       "pimComponentIndex": pimComponentIndex,
       "pimComponentBSRAddress": pimComponentBSRAddress,
       "pimComponentBSRExpiryTime": pimComponentBSRExpiryTime,
       "pimComponentCRPHoldTime": pimComponentCRPHoldTime,
       "pimComponentStatus": pimComponentStatus,
       "pimMIBConformance": pimMIBConformance,
       "pimMIBCompliances": pimMIBCompliances,
       "pimV1MIBCompliance": pimV1MIBCompliance,
       "pimSparseV2MIBCompliance": pimSparseV2MIBCompliance,
       "pimDenseV2MIBCompliance": pimDenseV2MIBCompliance,
       "pimMIBGroups": pimMIBGroups,
       "pimV2MIBGroup": pimV2MIBGroup,
       "pimV2CandidateRPMIBGroup": pimV2CandidateRPMIBGroup,
       "pimV1MIBGroup": pimV1MIBGroup,
       "pimDenseV2MIBGroup": pimDenseV2MIBGroup,
       "pimNextHopGroup": pimNextHopGroup,
       "pimAssertGroup": pimAssertGroup}
)
