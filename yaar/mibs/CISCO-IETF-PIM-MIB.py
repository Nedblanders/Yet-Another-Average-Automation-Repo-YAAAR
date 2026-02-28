# SNMP MIB module (CISCO-IETF-PIM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-PIM-MIB.my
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

(cIpMRouteAddrType,
 cIpMRouteGroup,
 cIpMRouteNextHopAddrType,
 cIpMRouteNextHopAddress,
 cIpMRouteNextHopGroup,
 cIpMRouteNextHopIfIndex,
 cIpMRouteNextHopSource,
 cIpMRouteNextHopSourceMask,
 cIpMRouteSource,
 cIpMRouteSourceMask) = mibBuilder.importSymbols(
    "CISCO-IETF-IPMROUTE-MIB",
    "cIpMRouteAddrType",
    "cIpMRouteGroup",
    "cIpMRouteNextHopAddrType",
    "cIpMRouteNextHopAddress",
    "cIpMRouteNextHopGroup",
    "cIpMRouteNextHopIfIndex",
    "cIpMRouteNextHopSource",
    "cIpMRouteNextHopSourceMask",
    "cIpMRouteSource",
    "cIpMRouteSourceMask")

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

(InetAddress,
 InetAddressPrefixLength,
 InetAddressType,
 InetVersion) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressPrefixLength",
    "InetAddressType",
    "InetVersion")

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

ciscoIetfPimMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 119)
)
if mibBuilder.loadTexts:
    ciscoIetfPimMIB.setRevisions(
        ("2005-02-22 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoIetfPimMIB.setLastUpdated("200502220000Z")
if mibBuilder.loadTexts:
    ciscoIetfPimMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIetfPimMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: cs-ipmulticast@cisco.com ")
if mibBuilder.loadTexts:
    ciscoIetfPimMIB.setDescription("Address family independent MIB module for management of PIM routers. This MIB module is based on RFC 2934 with additional MIB objects added to make it address family independent MIB. This Cisco MIB was created due to non availability of RFC or an Internet Draft, which can provide address family independent MIB for management of PIM routers. This MIB may later be deprecated with a stable RFC or an Internet Draft. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CPimNotifs_ObjectIdentity = ObjectIdentity
cPimNotifs = _CPimNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 0)
)
_CPimMIBObjects_ObjectIdentity = ObjectIdentity
cPimMIBObjects = _CPimMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1)
)
_CPim_ObjectIdentity = ObjectIdentity
cPim = _CPim_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1)
)


class _CPimJoinPruneInterval_Type(Unsigned32):
    """Custom type cPimJoinPruneInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CPimJoinPruneInterval_Type.__name__ = "Unsigned32"
_CPimJoinPruneInterval_Object = MibScalar
cPimJoinPruneInterval = _CPimJoinPruneInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 1),
    _CPimJoinPruneInterval_Type()
)
cPimJoinPruneInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cPimJoinPruneInterval.setStatus("current")
if mibBuilder.loadTexts:
    cPimJoinPruneInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cPimJoinPruneInterval.setDescription("The default interval at which periodic PIM-SM Join/Prune messages are to be sent.")
_CPimIfTable_Object = MibTable
cPimIfTable = _CPimIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cPimIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cPimIfTable.setDescription("The (conceptual) table listing the router's PIM interfaces. Along with PIM IGMP or MLD is enabled on all interfaces listed in this table.")
_CPimIfEntry_Object = MibTableRow
cPimIfEntry = _CPimIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 2, 1)
)
cPimIfEntry.setIndexNames(
    (0, "CISCO-IETF-PIM-MIB", "cPimIfIndex"),
    (0, "CISCO-IETF-PIM-MIB", "cPimIfInetVersion"),
)
if mibBuilder.loadTexts:
    cPimIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPimIfEntry.setDescription("An entry (conceptual row) in the pimIfTable.")
_CPimIfIndex_Type = InterfaceIndex
_CPimIfIndex_Object = MibTableColumn
cPimIfIndex = _CPimIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 2, 1, 1),
    _CPimIfIndex_Type()
)
cPimIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPimIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPimIfIndex.setDescription("The ifIndex value of this PIM interface.")
_CPimIfInetVersion_Type = InetVersion
_CPimIfInetVersion_Object = MibTableColumn
cPimIfInetVersion = _CPimIfInetVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 2, 1, 2),
    _CPimIfInetVersion_Type()
)
cPimIfInetVersion.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPimIfInetVersion.setStatus("current")
if mibBuilder.loadTexts:
    cPimIfInetVersion.setDescription("The Inet version of this row.")
_CPimIfAddressType_Type = InetAddressType
_CPimIfAddressType_Object = MibTableColumn
cPimIfAddressType = _CPimIfAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 2, 1, 3),
    _CPimIfAddressType_Type()
)
cPimIfAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cPimIfAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cPimIfAddressType.setDescription("This objects identifies type of InetAddress presented in cPimIfAddress and cPimIfDR ")


class _CPimIfAddress_Type(InetAddress):
    """Custom type cPimIfAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CPimIfAddress_Type.__name__ = "InetAddress"
_CPimIfAddress_Object = MibTableColumn
cPimIfAddress = _CPimIfAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 2, 1, 4),
    _CPimIfAddress_Type()
)
cPimIfAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cPimIfAddress.setStatus("current")
if mibBuilder.loadTexts:
    cPimIfAddress.setDescription("The Inet address of the PIM interface.")
_CPimIfNetMask_Type = InetAddressPrefixLength
_CPimIfNetMask_Object = MibTableColumn
cPimIfNetMask = _CPimIfNetMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 2, 1, 5),
    _CPimIfNetMask_Type()
)
cPimIfNetMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPimIfNetMask.setStatus("current")
if mibBuilder.loadTexts:
    cPimIfNetMask.setDescription("The network mask for the IP address of the PIM interface.")


class _CPimIfMode_Type(Integer32):
    """Custom type cPimIfMode based on Integer32"""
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


_CPimIfMode_Type.__name__ = "Integer32"
_CPimIfMode_Object = MibTableColumn
cPimIfMode = _CPimIfMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 2, 1, 6),
    _CPimIfMode_Type()
)
cPimIfMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cPimIfMode.setStatus("current")
if mibBuilder.loadTexts:
    cPimIfMode.setDescription("The configured mode of this PIM interface. A value of sparseDense is only valid for PIMv1. dense (1): indicates interface is running PIM dense mode sparse (2): indicates interface is running PIM sparse mode. sparseDense (3): indicates interface is running both dense and sparse mode.")


class _CPimIfDR_Type(InetAddress):
    """Custom type cPimIfDR based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CPimIfDR_Type.__name__ = "InetAddress"
_CPimIfDR_Object = MibTableColumn
cPimIfDR = _CPimIfDR_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 2, 1, 7),
    _CPimIfDR_Type()
)
cPimIfDR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPimIfDR.setStatus("current")
if mibBuilder.loadTexts:
    cPimIfDR.setDescription("The Designated Router on this PIM interface. For point-to- point interfaces, this object has the value 0.0.0.0 or 0::0")


class _CPimIfHelloInterval_Type(Unsigned32):
    """Custom type cPimIfHelloInterval based on Unsigned32"""
    defaultValue = 30

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CPimIfHelloInterval_Type.__name__ = "Unsigned32"
_CPimIfHelloInterval_Object = MibTableColumn
cPimIfHelloInterval = _CPimIfHelloInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 2, 1, 8),
    _CPimIfHelloInterval_Type()
)
cPimIfHelloInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cPimIfHelloInterval.setStatus("current")
if mibBuilder.loadTexts:
    cPimIfHelloInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cPimIfHelloInterval.setDescription("The frequency at which PIM Hello messages are transmitted on this interface.")


class _CPimIfJoinPruneInterval_Type(Unsigned32):
    """Custom type cPimIfJoinPruneInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CPimIfJoinPruneInterval_Type.__name__ = "Unsigned32"
_CPimIfJoinPruneInterval_Object = MibTableColumn
cPimIfJoinPruneInterval = _CPimIfJoinPruneInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 2, 1, 9),
    _CPimIfJoinPruneInterval_Type()
)
cPimIfJoinPruneInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cPimIfJoinPruneInterval.setStatus("current")
if mibBuilder.loadTexts:
    cPimIfJoinPruneInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cPimIfJoinPruneInterval.setDescription("The frequency at which PIM Join/Prune messages are transmitted on this PIM interface. The default value of this object is the pimJoinPruneInterval.")


class _CPimIfCBSRPreference_Type(Integer32):
    """Custom type cPimIfCBSRPreference based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 255),
    )


_CPimIfCBSRPreference_Type.__name__ = "Integer32"
_CPimIfCBSRPreference_Object = MibTableColumn
cPimIfCBSRPreference = _CPimIfCBSRPreference_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 2, 1, 10),
    _CPimIfCBSRPreference_Type()
)
cPimIfCBSRPreference.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cPimIfCBSRPreference.setStatus("current")
if mibBuilder.loadTexts:
    cPimIfCBSRPreference.setDescription("The preference value for the local interface as a candidate bootstrap router. The value of -1 is used to indicate that the local interface is not a candidate BSR interface.")
_CPimIfStatus_Type = RowStatus
_CPimIfStatus_Object = MibTableColumn
cPimIfStatus = _CPimIfStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 2, 1, 11),
    _CPimIfStatus_Type()
)
cPimIfStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cPimIfStatus.setStatus("current")
if mibBuilder.loadTexts:
    cPimIfStatus.setDescription("The status of this entry. Creating the entry enables PIM on the interface; destroying the entry disables PIM on the interface.")
_CPimNbrTable_Object = MibTable
cPimNbrTable = _CPimNbrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cPimNbrTable.setStatus("current")
if mibBuilder.loadTexts:
    cPimNbrTable.setDescription("The (conceptual) table listing the router's PIM neighbors.")
_CPimNbrEntry_Object = MibTableRow
cPimNbrEntry = _CPimNbrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 3, 1)
)
cPimNbrEntry.setIndexNames(
    (0, "CISCO-IETF-PIM-MIB", "cPimNbrIfIndex"),
    (0, "CISCO-IETF-PIM-MIB", "cPimNbrAddressType"),
    (0, "CISCO-IETF-PIM-MIB", "cPimNbrAddress"),
)
if mibBuilder.loadTexts:
    cPimNbrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPimNbrEntry.setDescription("An entry (conceptual row) in the pimNbrTable.")
_CPimNbrIfIndex_Type = InterfaceIndex
_CPimNbrIfIndex_Object = MibTableColumn
cPimNbrIfIndex = _CPimNbrIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 3, 1, 1),
    _CPimNbrIfIndex_Type()
)
cPimNbrIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPimNbrIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPimNbrIfIndex.setDescription("The value of ifIndex for the interface used to reach this PIM neighbor.")
_CPimNbrAddressType_Type = InetAddressType
_CPimNbrAddressType_Object = MibTableColumn
cPimNbrAddressType = _CPimNbrAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 3, 1, 2),
    _CPimNbrAddressType_Type()
)
cPimNbrAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPimNbrAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cPimNbrAddressType.setDescription("This objects identifies type of InetAddress presented in cPimNbrAddress.")


class _CPimNbrAddress_Type(InetAddress):
    """Custom type cPimNbrAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CPimNbrAddress_Type.__name__ = "InetAddress"
_CPimNbrAddress_Object = MibTableColumn
cPimNbrAddress = _CPimNbrAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 3, 1, 3),
    _CPimNbrAddress_Type()
)
cPimNbrAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPimNbrAddress.setStatus("current")
if mibBuilder.loadTexts:
    cPimNbrAddress.setDescription("The IP address of the PIM neighbor for which this entry contains information.")
_CPimNbrUpTime_Type = TimeTicks
_CPimNbrUpTime_Object = MibTableColumn
cPimNbrUpTime = _CPimNbrUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 3, 1, 4),
    _CPimNbrUpTime_Type()
)
cPimNbrUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPimNbrUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cPimNbrUpTime.setDescription("The time since this PIM neighbor (last) became a neighbor of the local router.")
_CPimNbrExpiryTime_Type = TimeTicks
_CPimNbrExpiryTime_Object = MibTableColumn
cPimNbrExpiryTime = _CPimNbrExpiryTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 3, 1, 5),
    _CPimNbrExpiryTime_Type()
)
cPimNbrExpiryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPimNbrExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    cPimNbrExpiryTime.setDescription("The minimum time remaining before this PIM neighbor will be aged out.")
_CPimInetMRouteTable_Object = MibTable
cPimInetMRouteTable = _CPimInetMRouteTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cPimInetMRouteTable.setStatus("current")
if mibBuilder.loadTexts:
    cPimInetMRouteTable.setDescription("The (conceptual) table listing PIM-specific information on a subset of the rows of the cIpMRouteTable defined in the IP Multicast MIB.")
_CPimInetMRouteEntry_Object = MibTableRow
cPimInetMRouteEntry = _CPimInetMRouteEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 4, 1)
)
cPimInetMRouteEntry.setIndexNames(
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteAddrType"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteGroup"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteSource"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteSourceMask"),
)
if mibBuilder.loadTexts:
    cPimInetMRouteEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPimInetMRouteEntry.setDescription("An entry (conceptual row) in the cPimInetMRouteTable. There is one entry per entry in the cIpMRouteTable whose incoming interface is running PIM.")
_CPimInetMRouteUpstreamAssertTime_Type = TimeTicks
_CPimInetMRouteUpstreamAssertTime_Object = MibTableColumn
cPimInetMRouteUpstreamAssertTime = _CPimInetMRouteUpstreamAssertTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 4, 1, 1),
    _CPimInetMRouteUpstreamAssertTime_Type()
)
cPimInetMRouteUpstreamAssertTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPimInetMRouteUpstreamAssertTime.setStatus("current")
if mibBuilder.loadTexts:
    cPimInetMRouteUpstreamAssertTime.setDescription("The time remaining before the router changes its upstream neighbor back to its RPF neighbor. This timer is called the Assert timer in the PIM Sparse and Dense mode specification. A value of 0 indicates that no Assert has changed the upstream neighbor away from the RPF neighbor.")


class _CPimInetMRouteAssertMetric_Type(Unsigned32):
    """Custom type cPimInetMRouteAssertMetric based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CPimInetMRouteAssertMetric_Type.__name__ = "Unsigned32"
_CPimInetMRouteAssertMetric_Object = MibTableColumn
cPimInetMRouteAssertMetric = _CPimInetMRouteAssertMetric_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 4, 1, 2),
    _CPimInetMRouteAssertMetric_Type()
)
cPimInetMRouteAssertMetric.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPimInetMRouteAssertMetric.setStatus("current")
if mibBuilder.loadTexts:
    cPimInetMRouteAssertMetric.setDescription("The metric advertised by the assert winner on the upstream interface, or 0 if no such assert is in received.")


class _CPimInetMRouteAssertMetricPref_Type(Unsigned32):
    """Custom type cPimInetMRouteAssertMetricPref based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CPimInetMRouteAssertMetricPref_Type.__name__ = "Unsigned32"
_CPimInetMRouteAssertMetricPref_Object = MibTableColumn
cPimInetMRouteAssertMetricPref = _CPimInetMRouteAssertMetricPref_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 4, 1, 3),
    _CPimInetMRouteAssertMetricPref_Type()
)
cPimInetMRouteAssertMetricPref.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPimInetMRouteAssertMetricPref.setStatus("current")
if mibBuilder.loadTexts:
    cPimInetMRouteAssertMetricPref.setDescription("The preference advertised by the assert winner on the upstream interface, or 0 if no such assert is in effect.")
_CPimInetMRouteAssertRPTBit_Type = TruthValue
_CPimInetMRouteAssertRPTBit_Object = MibTableColumn
cPimInetMRouteAssertRPTBit = _CPimInetMRouteAssertRPTBit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 4, 1, 4),
    _CPimInetMRouteAssertRPTBit_Type()
)
cPimInetMRouteAssertRPTBit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPimInetMRouteAssertRPTBit.setStatus("current")
if mibBuilder.loadTexts:
    cPimInetMRouteAssertRPTBit.setDescription("The value of the RPT-bit advertised by the assert winner on the upstream interface, or false if no such assert is in effect.")


class _CPimInetMRouteFlags_Type(Bits):
    """Custom type cPimInetMRouteFlags based on Bits"""
    namedValues = NamedValues(
        *(("rpt", 0),
          ("spt", 1))
    )

_CPimInetMRouteFlags_Type.__name__ = "Bits"
_CPimInetMRouteFlags_Object = MibTableColumn
cPimInetMRouteFlags = _CPimInetMRouteFlags_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 4, 1, 5),
    _CPimInetMRouteFlags_Type()
)
cPimInetMRouteFlags.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPimInetMRouteFlags.setStatus("current")
if mibBuilder.loadTexts:
    cPimInetMRouteFlags.setDescription("This object describes PIM-specific flags related to a multicast state entry. rpt (0): indicates the route is a shared-tree or RP-tree route. spt (1): indicates the route is a shortest-path-tree route.")
_CPimInetMRouteNextHopTable_Object = MibTable
cPimInetMRouteNextHopTable = _CPimInetMRouteNextHopTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 5)
)
if mibBuilder.loadTexts:
    cPimInetMRouteNextHopTable.setStatus("current")
if mibBuilder.loadTexts:
    cPimInetMRouteNextHopTable.setDescription("The (conceptual) table listing PIM-specific information on a subset of the rows of the cIpMRouteNextHopTable defined in the IP Multicast MIB.")
_CPimInetMRouteNextHopEntry_Object = MibTableRow
cPimInetMRouteNextHopEntry = _CPimInetMRouteNextHopEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 5, 1)
)
cPimInetMRouteNextHopEntry.setIndexNames(
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteNextHopAddrType"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteNextHopGroup"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteNextHopSource"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteNextHopSourceMask"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteNextHopIfIndex"),
    (0, "CISCO-IETF-IPMROUTE-MIB", "cIpMRouteNextHopAddress"),
)
if mibBuilder.loadTexts:
    cPimInetMRouteNextHopEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPimInetMRouteNextHopEntry.setDescription("An entry (conceptual row) in the cPimInetMRouteNextHopTable. There is one entry per entry in the cIpMRouteNextHopTable whose interface is running PIM and whose cIpMRouteNextHopState is pruned(1).")


class _CPimInetMRouteNextHopPruneReason_Type(Integer32):
    """Custom type cPimInetMRouteNextHopPruneReason based on Integer32"""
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


_CPimInetMRouteNextHopPruneReason_Type.__name__ = "Integer32"
_CPimInetMRouteNextHopPruneReason_Object = MibTableColumn
cPimInetMRouteNextHopPruneReason = _CPimInetMRouteNextHopPruneReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 5, 1, 2),
    _CPimInetMRouteNextHopPruneReason_Type()
)
cPimInetMRouteNextHopPruneReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPimInetMRouteNextHopPruneReason.setStatus("current")
if mibBuilder.loadTexts:
    cPimInetMRouteNextHopPruneReason.setDescription("This object indicates the reason why downstream interface was pruned, prune (1): indicates downstream interface was pruned in response to a PIM prune message. assert (3): indicates downstream interface was pruned due to PIM assert processing.")
_CPimRPMapTable_Object = MibTable
cPimRPMapTable = _CPimRPMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 6)
)
if mibBuilder.loadTexts:
    cPimRPMapTable.setStatus("current")
if mibBuilder.loadTexts:
    cPimRPMapTable.setDescription("The (conceptual) table listing PIM information for candidate Rendezvous Points (RPs) for IP multicast groups. When the local router is the BSR, this information is obtained from received Candidate-RP-Advertisements. When the local router is not the BSR, this information is obtained from received RP-Set messages.")
_CPimRPMapEntry_Object = MibTableRow
cPimRPMapEntry = _CPimRPMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 6, 1)
)
cPimRPMapEntry.setIndexNames(
    (0, "CISCO-IETF-PIM-MIB", "cPimRPMapComponent"),
    (0, "CISCO-IETF-PIM-MIB", "cPimRPMapAddrType"),
    (0, "CISCO-IETF-PIM-MIB", "cPimRPMapGroupAddress"),
    (0, "CISCO-IETF-PIM-MIB", "cPimRPMapGroupMask"),
    (0, "CISCO-IETF-PIM-MIB", "cPimRPMapAddress"),
)
if mibBuilder.loadTexts:
    cPimRPMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPimRPMapEntry.setDescription("An entry (conceptual row) in the pimRPsTable.")


class _CPimRPMapComponent_Type(Unsigned32):
    """Custom type cPimRPMapComponent based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CPimRPMapComponent_Type.__name__ = "Unsigned32"
_CPimRPMapComponent_Object = MibTableColumn
cPimRPMapComponent = _CPimRPMapComponent_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 6, 1, 1),
    _CPimRPMapComponent_Type()
)
cPimRPMapComponent.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPimRPMapComponent.setStatus("current")
if mibBuilder.loadTexts:
    cPimRPMapComponent.setDescription(" A number uniquely identifying the component. Each protocol instance connected to a separate domain should have a different index value.")
_CPimRPMapAddrType_Type = InetAddressType
_CPimRPMapAddrType_Object = MibTableColumn
cPimRPMapAddrType = _CPimRPMapAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 6, 1, 2),
    _CPimRPMapAddrType_Type()
)
cPimRPMapAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPimRPMapAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cPimRPMapAddrType.setDescription("Type of Inet address presented in this row. This includes cPimRPMapGroupAddress and cPimRPMapAddress")


class _CPimRPMapGroupAddress_Type(InetAddress):
    """Custom type cPimRPMapGroupAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CPimRPMapGroupAddress_Type.__name__ = "InetAddress"
_CPimRPMapGroupAddress_Object = MibTableColumn
cPimRPMapGroupAddress = _CPimRPMapGroupAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 6, 1, 3),
    _CPimRPMapGroupAddress_Type()
)
cPimRPMapGroupAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPimRPMapGroupAddress.setStatus("current")
if mibBuilder.loadTexts:
    cPimRPMapGroupAddress.setDescription("The IP multicast group address which, when combined with pimRPsGroupMask, gives the group prefix for which this entry contains information about the Candidate-RP.")
_CPimRPMapGroupMask_Type = InetAddressPrefixLength
_CPimRPMapGroupMask_Object = MibTableColumn
cPimRPMapGroupMask = _CPimRPMapGroupMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 6, 1, 4),
    _CPimRPMapGroupMask_Type()
)
cPimRPMapGroupMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPimRPMapGroupMask.setStatus("current")
if mibBuilder.loadTexts:
    cPimRPMapGroupMask.setDescription("The multicast group address mask which, when combined with pimRPsGroupAddress, gives the group prefix for which this entry contains information about the Candidate-RP.")


class _CPimRPMapAddress_Type(InetAddress):
    """Custom type cPimRPMapAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CPimRPMapAddress_Type.__name__ = "InetAddress"
_CPimRPMapAddress_Object = MibTableColumn
cPimRPMapAddress = _CPimRPMapAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 6, 1, 5),
    _CPimRPMapAddress_Type()
)
cPimRPMapAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPimRPMapAddress.setStatus("current")
if mibBuilder.loadTexts:
    cPimRPMapAddress.setDescription("The IP address of the Candidate-RP.")


class _CPimRPMapHoldTime_Type(Unsigned32):
    """Custom type cPimRPMapHoldTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CPimRPMapHoldTime_Type.__name__ = "Unsigned32"
_CPimRPMapHoldTime_Object = MibTableColumn
cPimRPMapHoldTime = _CPimRPMapHoldTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 6, 1, 6),
    _CPimRPMapHoldTime_Type()
)
cPimRPMapHoldTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPimRPMapHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    cPimRPMapHoldTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cPimRPMapHoldTime.setDescription("The holdtime of a Candidate-RP. If the local router is not the BSR, this value is 0.")
_CPimRPMapExpiryTime_Type = TimeTicks
_CPimRPMapExpiryTime_Object = MibTableColumn
cPimRPMapExpiryTime = _CPimRPMapExpiryTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 6, 1, 7),
    _CPimRPMapExpiryTime_Type()
)
cPimRPMapExpiryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPimRPMapExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    cPimRPMapExpiryTime.setDescription("The minimum time remaining before the Candidate-RP will be declared down. If the local router is not the BSR, this value is 0.")
_CPimCRPTable_Object = MibTable
cPimCRPTable = _CPimCRPTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 7)
)
if mibBuilder.loadTexts:
    cPimCRPTable.setStatus("current")
if mibBuilder.loadTexts:
    cPimCRPTable.setDescription("The (conceptual) table listing the IP multicast groups for which the local router is to advertise itself as a Candidate-RP when the value of cPimComponentCRPHoldTime is non-zero. If this table is empty, then the local router will advertise itself as a Candidate-RP for all groups (providing the value of cPimComponentCRPHoldTime is non- zero).")
_CPimCRPEntry_Object = MibTableRow
cPimCRPEntry = _CPimCRPEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 7, 1)
)
cPimCRPEntry.setIndexNames(
    (0, "CISCO-IETF-PIM-MIB", "cPimCRPAddrType"),
    (0, "CISCO-IETF-PIM-MIB", "cPimCRPGroupAddress"),
    (0, "CISCO-IETF-PIM-MIB", "cPimCRPGroupMask"),
)
if mibBuilder.loadTexts:
    cPimCRPEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPimCRPEntry.setDescription("An entry (conceptual row) in the cPimCRPTable.")
_CPimCRPAddrType_Type = InetAddressType
_CPimCRPAddrType_Object = MibTableColumn
cPimCRPAddrType = _CPimCRPAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 7, 1, 1),
    _CPimCRPAddrType_Type()
)
cPimCRPAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPimCRPAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cPimCRPAddrType.setDescription("Type of Inet address presented in this row. This includes cPimCRPGroupAddress and cPimCRPAddress")


class _CPimCRPGroupAddress_Type(InetAddress):
    """Custom type cPimCRPGroupAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CPimCRPGroupAddress_Type.__name__ = "InetAddress"
_CPimCRPGroupAddress_Object = MibTableColumn
cPimCRPGroupAddress = _CPimCRPGroupAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 7, 1, 2),
    _CPimCRPGroupAddress_Type()
)
cPimCRPGroupAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPimCRPGroupAddress.setStatus("current")
if mibBuilder.loadTexts:
    cPimCRPGroupAddress.setDescription("The IP multicast group address which, when combined with cPimCRPGroupMask, identifies a group prefix for which the local router will advertise itself as a Candidate-RP.")
_CPimCRPGroupMask_Type = InetAddressPrefixLength
_CPimCRPGroupMask_Object = MibTableColumn
cPimCRPGroupMask = _CPimCRPGroupMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 7, 1, 3),
    _CPimCRPGroupMask_Type()
)
cPimCRPGroupMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPimCRPGroupMask.setStatus("current")
if mibBuilder.loadTexts:
    cPimCRPGroupMask.setDescription("The multicast group address mask which, when combined with cPimCRPGroupMask, identifies a group prefix for which the local router will advertise itself as a Candidate-RP.")


class _CPimCRPAddress_Type(InetAddress):
    """Custom type cPimCRPAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CPimCRPAddress_Type.__name__ = "InetAddress"
_CPimCRPAddress_Object = MibTableColumn
cPimCRPAddress = _CPimCRPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 7, 1, 4),
    _CPimCRPAddress_Type()
)
cPimCRPAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cPimCRPAddress.setStatus("current")
if mibBuilder.loadTexts:
    cPimCRPAddress.setDescription("The (unicast) address of the interface which will be advertised as a Candidate-RP.")
_CPimCRPRowStatus_Type = RowStatus
_CPimCRPRowStatus_Object = MibTableColumn
cPimCRPRowStatus = _CPimCRPRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 7, 1, 5),
    _CPimCRPRowStatus_Type()
)
cPimCRPRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cPimCRPRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cPimCRPRowStatus.setDescription("The status of this row, by which new entries may be created, or old entries deleted from this table.")
_CPimComponentTable_Object = MibTable
cPimComponentTable = _CPimComponentTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 8)
)
if mibBuilder.loadTexts:
    cPimComponentTable.setStatus("current")
if mibBuilder.loadTexts:
    cPimComponentTable.setDescription("The (conceptual) table containing objects specific to a PIM domain. One row exists for each domain to which the router is connected. A PIM-SM domain is defined as an area of the network over which Bootstrap messages are forwarded. Typically, a PIM-SM router will be a member of exactly one domain. This table also supports, however, routers which may form a border between two PIM-SM domains and do not forward Bootstrap messages between them.")
_CPimComponentEntry_Object = MibTableRow
cPimComponentEntry = _CPimComponentEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 8, 1)
)
cPimComponentEntry.setIndexNames(
    (0, "CISCO-IETF-PIM-MIB", "cPimComponentIndex"),
)
if mibBuilder.loadTexts:
    cPimComponentEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPimComponentEntry.setDescription("An entry (conceptual row) in the cPimComponentTable.")


class _CPimComponentIndex_Type(Unsigned32):
    """Custom type cPimComponentIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CPimComponentIndex_Type.__name__ = "Unsigned32"
_CPimComponentIndex_Object = MibTableColumn
cPimComponentIndex = _CPimComponentIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 8, 1, 1),
    _CPimComponentIndex_Type()
)
cPimComponentIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPimComponentIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPimComponentIndex.setDescription("A number uniquely identifying the component. Each protocol instance connected to a separate domain should have a different index value. Routers that only support membership in a single PIM-SM domain should use a cPimComponentIndex value of 1.")
_CPimComponentBSRAddrType_Type = InetAddressType
_CPimComponentBSRAddrType_Object = MibTableColumn
cPimComponentBSRAddrType = _CPimComponentBSRAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 8, 1, 2),
    _CPimComponentBSRAddrType_Type()
)
cPimComponentBSRAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cPimComponentBSRAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cPimComponentBSRAddrType.setDescription("Type of Inet address presented in cPimComponentBSRAddress.")


class _CPimComponentBSRAddress_Type(InetAddress):
    """Custom type cPimComponentBSRAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_CPimComponentBSRAddress_Type.__name__ = "InetAddress"
_CPimComponentBSRAddress_Object = MibTableColumn
cPimComponentBSRAddress = _CPimComponentBSRAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 8, 1, 3),
    _CPimComponentBSRAddress_Type()
)
cPimComponentBSRAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cPimComponentBSRAddress.setStatus("current")
if mibBuilder.loadTexts:
    cPimComponentBSRAddress.setDescription("The IP address of the bootstrap router (BSR) for the local PIM region.")
_CPimComponentBSRExpiryTime_Type = TimeTicks
_CPimComponentBSRExpiryTime_Object = MibTableColumn
cPimComponentBSRExpiryTime = _CPimComponentBSRExpiryTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 8, 1, 4),
    _CPimComponentBSRExpiryTime_Type()
)
cPimComponentBSRExpiryTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cPimComponentBSRExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    cPimComponentBSRExpiryTime.setDescription("The minimum time remaining before the bootstrap router in the local domain will be declared down. For candidate BSRs, this is the time until the component sends an RP-Set message. For other routers, this is the time until it may accept an RP-Set message from a lower candidate BSR.")


class _CPimComponentCRPHoldTime_Type(Unsigned32):
    """Custom type cPimComponentCRPHoldTime based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CPimComponentCRPHoldTime_Type.__name__ = "Unsigned32"
_CPimComponentCRPHoldTime_Object = MibTableColumn
cPimComponentCRPHoldTime = _CPimComponentCRPHoldTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 8, 1, 5),
    _CPimComponentCRPHoldTime_Type()
)
cPimComponentCRPHoldTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cPimComponentCRPHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    cPimComponentCRPHoldTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cPimComponentCRPHoldTime.setDescription("The holdtime of the component when it is a candidate RP in the local domain. The value of 0 is used to indicate that the local system is not a Candidate-RP.")
_CPimComponentStatus_Type = RowStatus
_CPimComponentStatus_Object = MibTableColumn
cPimComponentStatus = _CPimComponentStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 1, 1, 8, 1, 6),
    _CPimComponentStatus_Type()
)
cPimComponentStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cPimComponentStatus.setStatus("current")
if mibBuilder.loadTexts:
    cPimComponentStatus.setDescription("The status of this entry. Creating the entry creates another protocol instance; destroying the entry disables a protocol instance.")
_CPimMIBConformance_ObjectIdentity = ObjectIdentity
cPimMIBConformance = _CPimMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 2)
)
_CPimMIBCompliances_ObjectIdentity = ObjectIdentity
cPimMIBCompliances = _CPimMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 2, 1)
)
_CPimMIBGroups_ObjectIdentity = ObjectIdentity
cPimMIBGroups = _CPimMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 2, 2)
)

# Managed Objects groups

cPimV2MIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 2, 2, 2)
)
cPimV2MIBGroup.setObjects(
      *(("CISCO-IETF-PIM-MIB", "cPimJoinPruneInterval"),
        ("CISCO-IETF-PIM-MIB", "cPimNbrUpTime"),
        ("CISCO-IETF-PIM-MIB", "cPimNbrExpiryTime"),
        ("CISCO-IETF-PIM-MIB", "cPimIfAddressType"),
        ("CISCO-IETF-PIM-MIB", "cPimIfAddress"),
        ("CISCO-IETF-PIM-MIB", "cPimIfNetMask"),
        ("CISCO-IETF-PIM-MIB", "cPimIfDR"),
        ("CISCO-IETF-PIM-MIB", "cPimIfHelloInterval"),
        ("CISCO-IETF-PIM-MIB", "cPimIfStatus"),
        ("CISCO-IETF-PIM-MIB", "cPimIfJoinPruneInterval"),
        ("CISCO-IETF-PIM-MIB", "cPimIfCBSRPreference"),
        ("CISCO-IETF-PIM-MIB", "cPimIfMode"),
        ("CISCO-IETF-PIM-MIB", "cPimRPMapHoldTime"),
        ("CISCO-IETF-PIM-MIB", "cPimRPMapExpiryTime"),
        ("CISCO-IETF-PIM-MIB", "cPimComponentBSRAddrType"),
        ("CISCO-IETF-PIM-MIB", "cPimComponentBSRAddress"),
        ("CISCO-IETF-PIM-MIB", "cPimComponentBSRExpiryTime"),
        ("CISCO-IETF-PIM-MIB", "cPimComponentCRPHoldTime"),
        ("CISCO-IETF-PIM-MIB", "cPimComponentStatus"),
        ("CISCO-IETF-PIM-MIB", "cPimInetMRouteFlags"),
        ("CISCO-IETF-PIM-MIB", "cPimInetMRouteUpstreamAssertTime"))
)
if mibBuilder.loadTexts:
    cPimV2MIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    cPimV2MIBGroup.setDescription("A collection of objects to support management of PIM Sparse Mode (version 2) routers.")

cPimDenseV2MIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 2, 2, 3)
)
cPimDenseV2MIBGroup.setObjects(
      *(("CISCO-IETF-PIM-MIB", "cPimNbrUpTime"),
        ("CISCO-IETF-PIM-MIB", "cPimNbrExpiryTime"),
        ("CISCO-IETF-PIM-MIB", "cPimIfAddress"),
        ("CISCO-IETF-PIM-MIB", "cPimIfNetMask"),
        ("CISCO-IETF-PIM-MIB", "cPimIfDR"),
        ("CISCO-IETF-PIM-MIB", "cPimIfHelloInterval"),
        ("CISCO-IETF-PIM-MIB", "cPimIfStatus"),
        ("CISCO-IETF-PIM-MIB", "cPimIfMode"))
)
if mibBuilder.loadTexts:
    cPimDenseV2MIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    cPimDenseV2MIBGroup.setDescription("A collection of objects to support management of PIM Dense Mode (version 2) routers.")

cPimV2CRPMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 2, 2, 4)
)
cPimV2CRPMIBGroup.setObjects(
      *(("CISCO-IETF-PIM-MIB", "cPimCRPAddress"),
        ("CISCO-IETF-PIM-MIB", "cPimCRPRowStatus"))
)
if mibBuilder.loadTexts:
    cPimV2CRPMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    cPimV2CRPMIBGroup.setDescription("A collection of objects to support configuration of which groups a router is to advertise itself as a Candidate-RP.")

cPimNextHopGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 2, 2, 5)
)
cPimNextHopGroup.setObjects(
    ("CISCO-IETF-PIM-MIB", "cPimInetMRouteNextHopPruneReason")
)
if mibBuilder.loadTexts:
    cPimNextHopGroup.setStatus("current")
if mibBuilder.loadTexts:
    cPimNextHopGroup.setDescription("A collection of optional objects to provide per-next hop information for diagnostic purposes. Supporting this group may add a large number of instances to a tree walk, but the information in this group can be extremely useful in tracking down multicast connectivity problems.")

cPimAssertGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 2, 2, 6)
)
cPimAssertGroup.setObjects(
      *(("CISCO-IETF-PIM-MIB", "cPimInetMRouteAssertMetric"),
        ("CISCO-IETF-PIM-MIB", "cPimInetMRouteAssertMetricPref"),
        ("CISCO-IETF-PIM-MIB", "cPimInetMRouteAssertRPTBit"))
)
if mibBuilder.loadTexts:
    cPimAssertGroup.setStatus("current")
if mibBuilder.loadTexts:
    cPimAssertGroup.setDescription("A collection of optional objects to provide extra information about the assert election process. There is no protocol reason to keep such information, but some implementations may already keep this information and make it available. These objects can also be very useful in debugging connectivity or duplicate packet problems, especially if the assert winner does not support the PIM and IP Multicast MIBs.")


# Notification objects

cPimNbrLoss = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 0, 2)
)
cPimNbrLoss.setObjects(
    ("CISCO-IETF-PIM-MIB", "cPimNbrUpTime")
)
if mibBuilder.loadTexts:
    cPimNbrLoss.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cPimNbrLoss.setDescription("A cPimNbrLoss trap signifies the loss of an adjacency with a neighbor. This trap should be generated when the neighbor timer expires, and the router has no other neighbors on the same interface with a lower IP address than itself.")


# Notifications groups

cPimNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 2, 2, 1)
)
cPimNotificationGroup.setObjects(
    ("CISCO-IETF-PIM-MIB", "cPimNbrLoss")
)
if mibBuilder.loadTexts:
    cPimNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cPimNotificationGroup.setDescription("A collection of notifications for signaling important PIM events.")


# Agent capabilities


# Module compliance

cPimSparseV2MIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 2, 1, 1)
)
cPimSparseV2MIBCompliance.setObjects(
      *(("CISCO-IETF-PIM-MIB", "cPimV2MIBGroup"),
        ("CISCO-IETF-PIM-MIB", "cPimV2CRPMIBGroup"))
)
if mibBuilder.loadTexts:
    cPimSparseV2MIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cPimSparseV2MIBCompliance.setDescription("The compliance statement for routers running PIM Sparse Mode and implementing the PIM MIB.")

cPimDenseV2MIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 119, 2, 1, 2)
)
cPimDenseV2MIBCompliance.setObjects(
    ("CISCO-IETF-PIM-MIB", "cPimDenseV2MIBGroup")
)
if mibBuilder.loadTexts:
    cPimDenseV2MIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cPimDenseV2MIBCompliance.setDescription("The compliance statement for routers running PIM Dense Mode and implementing the PIM MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-PIM-MIB",
    **{"ciscoIetfPimMIB": ciscoIetfPimMIB,
       "cPimNotifs": cPimNotifs,
       "cPimNbrLoss": cPimNbrLoss,
       "cPimMIBObjects": cPimMIBObjects,
       "cPim": cPim,
       "cPimJoinPruneInterval": cPimJoinPruneInterval,
       "cPimIfTable": cPimIfTable,
       "cPimIfEntry": cPimIfEntry,
       "cPimIfIndex": cPimIfIndex,
       "cPimIfInetVersion": cPimIfInetVersion,
       "cPimIfAddressType": cPimIfAddressType,
       "cPimIfAddress": cPimIfAddress,
       "cPimIfNetMask": cPimIfNetMask,
       "cPimIfMode": cPimIfMode,
       "cPimIfDR": cPimIfDR,
       "cPimIfHelloInterval": cPimIfHelloInterval,
       "cPimIfJoinPruneInterval": cPimIfJoinPruneInterval,
       "cPimIfCBSRPreference": cPimIfCBSRPreference,
       "cPimIfStatus": cPimIfStatus,
       "cPimNbrTable": cPimNbrTable,
       "cPimNbrEntry": cPimNbrEntry,
       "cPimNbrIfIndex": cPimNbrIfIndex,
       "cPimNbrAddressType": cPimNbrAddressType,
       "cPimNbrAddress": cPimNbrAddress,
       "cPimNbrUpTime": cPimNbrUpTime,
       "cPimNbrExpiryTime": cPimNbrExpiryTime,
       "cPimInetMRouteTable": cPimInetMRouteTable,
       "cPimInetMRouteEntry": cPimInetMRouteEntry,
       "cPimInetMRouteUpstreamAssertTime": cPimInetMRouteUpstreamAssertTime,
       "cPimInetMRouteAssertMetric": cPimInetMRouteAssertMetric,
       "cPimInetMRouteAssertMetricPref": cPimInetMRouteAssertMetricPref,
       "cPimInetMRouteAssertRPTBit": cPimInetMRouteAssertRPTBit,
       "cPimInetMRouteFlags": cPimInetMRouteFlags,
       "cPimInetMRouteNextHopTable": cPimInetMRouteNextHopTable,
       "cPimInetMRouteNextHopEntry": cPimInetMRouteNextHopEntry,
       "cPimInetMRouteNextHopPruneReason": cPimInetMRouteNextHopPruneReason,
       "cPimRPMapTable": cPimRPMapTable,
       "cPimRPMapEntry": cPimRPMapEntry,
       "cPimRPMapComponent": cPimRPMapComponent,
       "cPimRPMapAddrType": cPimRPMapAddrType,
       "cPimRPMapGroupAddress": cPimRPMapGroupAddress,
       "cPimRPMapGroupMask": cPimRPMapGroupMask,
       "cPimRPMapAddress": cPimRPMapAddress,
       "cPimRPMapHoldTime": cPimRPMapHoldTime,
       "cPimRPMapExpiryTime": cPimRPMapExpiryTime,
       "cPimCRPTable": cPimCRPTable,
       "cPimCRPEntry": cPimCRPEntry,
       "cPimCRPAddrType": cPimCRPAddrType,
       "cPimCRPGroupAddress": cPimCRPGroupAddress,
       "cPimCRPGroupMask": cPimCRPGroupMask,
       "cPimCRPAddress": cPimCRPAddress,
       "cPimCRPRowStatus": cPimCRPRowStatus,
       "cPimComponentTable": cPimComponentTable,
       "cPimComponentEntry": cPimComponentEntry,
       "cPimComponentIndex": cPimComponentIndex,
       "cPimComponentBSRAddrType": cPimComponentBSRAddrType,
       "cPimComponentBSRAddress": cPimComponentBSRAddress,
       "cPimComponentBSRExpiryTime": cPimComponentBSRExpiryTime,
       "cPimComponentCRPHoldTime": cPimComponentCRPHoldTime,
       "cPimComponentStatus": cPimComponentStatus,
       "cPimMIBConformance": cPimMIBConformance,
       "cPimMIBCompliances": cPimMIBCompliances,
       "cPimSparseV2MIBCompliance": cPimSparseV2MIBCompliance,
       "cPimDenseV2MIBCompliance": cPimDenseV2MIBCompliance,
       "cPimMIBGroups": cPimMIBGroups,
       "cPimNotificationGroup": cPimNotificationGroup,
       "cPimV2MIBGroup": cPimV2MIBGroup,
       "cPimDenseV2MIBGroup": cPimDenseV2MIBGroup,
       "cPimV2CRPMIBGroup": cPimV2CRPMIBGroup,
       "cPimNextHopGroup": cPimNextHopGroup,
       "cPimAssertGroup": cPimAssertGroup}
)
