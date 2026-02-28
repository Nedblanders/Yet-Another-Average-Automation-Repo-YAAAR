# SNMP MIB module (CISCO-VINES-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VINES-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:11:31 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoVinesMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 17)
)
if mibBuilder.loadTexts:
    ciscoVinesMIB.setRevisions(
        ("1995-06-07 00:00",
         "1994-12-21 00:00",
         "1994-11-30 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVinesMIB.setLastUpdated("9506070000Z")
if mibBuilder.loadTexts:
    ciscoVinesMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVinesMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")


# Types definitions


# TEXTUAL-CONVENTIONS



class VinesNetworkNumber(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "A VINES network number, that is, the first four bytes of a VINES internetwork address."


class VinesHostNumber(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )

    if mibBuilder.loadTexts:
        description = "A VINES host number, that is, the last two bytes of a VINES internetwork address."


class VinesMetric(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 819200),
    )

    if mibBuilder.loadTexts:
        description = "A VINES routing metric. Due to internal storage format, some values are not possible. Once a metric is set, the agent will automatically adjust to the nearest possible value. Implementor's note: internally the high order 12 bits are each 200ms. The low order 4 bits represent 0-15 increments of 12.5ms each."


# MIB Managed Objects in the order of their OIDs

_CiscoVinesMIBObjects_ObjectIdentity = ObjectIdentity
ciscoVinesMIBObjects = _CiscoVinesMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1)
)
_CvBasic_ObjectIdentity = ObjectIdentity
cvBasic = _CvBasic_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 1)
)
_CvBasicNetwork_Type = VinesNetworkNumber
_CvBasicNetwork_Object = MibScalar
cvBasicNetwork = _CvBasicNetwork_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 1, 1),
    _CvBasicNetwork_Type()
)
cvBasicNetwork.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvBasicNetwork.setStatus("current")
if mibBuilder.loadTexts:
    cvBasicNetwork.setDescription("VINES network number of this router.")
_CvBasicHost_Type = VinesHostNumber
_CvBasicHost_Object = MibScalar
cvBasicHost = _CvBasicHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 1, 2),
    _CvBasicHost_Type()
)
cvBasicHost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvBasicHost.setStatus("current")
if mibBuilder.loadTexts:
    cvBasicHost.setDescription("VINES host (subnetwork) number of this router.")
_CvBasicNextClient_Type = VinesHostNumber
_CvBasicNextClient_Object = MibScalar
cvBasicNextClient = _CvBasicNextClient_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 1, 3),
    _CvBasicNextClient_Type()
)
cvBasicNextClient.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvBasicNextClient.setStatus("current")
if mibBuilder.loadTexts:
    cvBasicNextClient.setDescription("Next VINES client host (subnetwork) number to be assigned by this router.")
_CvForwarding_ObjectIdentity = ObjectIdentity
cvForwarding = _CvForwarding_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2)
)
_CvForwNeighborNeighborCount_Type = Gauge32
_CvForwNeighborNeighborCount_Object = MibScalar
cvForwNeighborNeighborCount = _CvForwNeighborNeighborCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 1),
    _CvForwNeighborNeighborCount_Type()
)
cvForwNeighborNeighborCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwNeighborNeighborCount.setStatus("current")
if mibBuilder.loadTexts:
    cvForwNeighborNeighborCount.setDescription("The number of neighbors in the neighbor table, cvForwNeighborTable.")
_CvForwNeighborPathCount_Type = Gauge32
_CvForwNeighborPathCount_Object = MibScalar
cvForwNeighborPathCount = _CvForwNeighborPathCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 2),
    _CvForwNeighborPathCount_Type()
)
cvForwNeighborPathCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwNeighborPathCount.setStatus("current")
if mibBuilder.loadTexts:
    cvForwNeighborPathCount.setDescription("The number of paths in the neighbor table, cvForwNeighborTable.")
_CvForwNeighborVersion_Type = Integer32
_CvForwNeighborVersion_Object = MibScalar
cvForwNeighborVersion = _CvForwNeighborVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 3),
    _CvForwNeighborVersion_Type()
)
cvForwNeighborVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwNeighborVersion.setStatus("current")
if mibBuilder.loadTexts:
    cvForwNeighborVersion.setDescription("The version number of the neighbor table, cvForwNeighborTable, incremented each time a route or path is added or deleted.")
_CvForwNeighborTable_Object = MibTable
cvForwNeighborTable = _CvForwNeighborTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 4)
)
if mibBuilder.loadTexts:
    cvForwNeighborTable.setStatus("current")
if mibBuilder.loadTexts:
    cvForwNeighborTable.setDescription("A table of information about neighbors of this router.")
_CvForwNeighborEntry_Object = MibTableRow
cvForwNeighborEntry = _CvForwNeighborEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 4, 1)
)
cvForwNeighborEntry.setIndexNames(
    (0, "CISCO-VINES-MIB", "cvForwNeighborNetwork"),
    (0, "CISCO-VINES-MIB", "cvForwNeighborHost"),
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-VINES-MIB", "cvForwNeighborPhysAddress"),
)
if mibBuilder.loadTexts:
    cvForwNeighborEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvForwNeighborEntry.setDescription("Information about a neighbor of this router. Entries are indexed by network interface (ifIndex) as there may be more than one path to a given neighbor.")
_CvForwNeighborNetwork_Type = VinesNetworkNumber
_CvForwNeighborNetwork_Object = MibTableColumn
cvForwNeighborNetwork = _CvForwNeighborNetwork_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 4, 1, 1),
    _CvForwNeighborNetwork_Type()
)
cvForwNeighborNetwork.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvForwNeighborNetwork.setStatus("current")
if mibBuilder.loadTexts:
    cvForwNeighborNetwork.setDescription("The network part of the neighbor's VINES internet address.")
_CvForwNeighborHost_Type = VinesHostNumber
_CvForwNeighborHost_Object = MibTableColumn
cvForwNeighborHost = _CvForwNeighborHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 4, 1, 2),
    _CvForwNeighborHost_Type()
)
cvForwNeighborHost.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvForwNeighborHost.setStatus("current")
if mibBuilder.loadTexts:
    cvForwNeighborHost.setDescription("The host part of the neighbor's VINES internet address.")
_CvForwNeighborPhysAddress_Type = PhysAddress
_CvForwNeighborPhysAddress_Object = MibTableColumn
cvForwNeighborPhysAddress = _CvForwNeighborPhysAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 4, 1, 3),
    _CvForwNeighborPhysAddress_Type()
)
cvForwNeighborPhysAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvForwNeighborPhysAddress.setStatus("current")
if mibBuilder.loadTexts:
    cvForwNeighborPhysAddress.setDescription("The neighbor's physical address on the network interface indicated by this entry's ifIndex, interpreted according to ifType at ifIndex in ifTable.")


class _CvForwNeighborSource_Type(Integer32):
    """Custom type cvForwNeighborSource based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8)
        )
    )
    namedValues = NamedValues(
        *(("unrecognized", 1),
          ("self", 2),
          ("rtpRedirect", 3),
          ("rtpUpdate", 4),
          ("manualRoute", 5),
          ("igrp", 6),
          ("test", 7),
          ("manualNeighbor", 8))
    )


_CvForwNeighborSource_Type.__name__ = "Integer32"
_CvForwNeighborSource_Object = MibTableColumn
cvForwNeighborSource = _CvForwNeighborSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 4, 1, 4),
    _CvForwNeighborSource_Type()
)
cvForwNeighborSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwNeighborSource.setStatus("current")
if mibBuilder.loadTexts:
    cvForwNeighborSource.setDescription("The source of this entry.")


class _CvForwNeighborRtpVersion_Type(Integer32):
    """Custom type cvForwNeighborRtpVersion based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CvForwNeighborRtpVersion_Type.__name__ = "Integer32"
_CvForwNeighborRtpVersion_Object = MibTableColumn
cvForwNeighborRtpVersion = _CvForwNeighborRtpVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 4, 1, 5),
    _CvForwNeighborRtpVersion_Type()
)
cvForwNeighborRtpVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwNeighborRtpVersion.setStatus("current")
if mibBuilder.loadTexts:
    cvForwNeighborRtpVersion.setDescription("The version of RTP through which the entry was learned.")


class _CvForwNeighborUsageType_Type(Integer32):
    """Custom type cvForwNeighborUsageType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("next", 1),
          ("roundRobin", 2),
          ("backup", 3))
    )


_CvForwNeighborUsageType_Type.__name__ = "Integer32"
_CvForwNeighborUsageType_Object = MibTableColumn
cvForwNeighborUsageType = _CvForwNeighborUsageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 4, 1, 6),
    _CvForwNeighborUsageType_Type()
)
cvForwNeighborUsageType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwNeighborUsageType.setStatus("current")
if mibBuilder.loadTexts:
    cvForwNeighborUsageType.setDescription("The way in which this path will be used to forward a message.")


class _CvForwNeighborAge_Type(Integer32):
    """Custom type cvForwNeighborAge based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 65535),
    )


_CvForwNeighborAge_Type.__name__ = "Integer32"
_CvForwNeighborAge_Object = MibTableColumn
cvForwNeighborAge = _CvForwNeighborAge_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 4, 1, 7),
    _CvForwNeighborAge_Type()
)
cvForwNeighborAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwNeighborAge.setStatus("current")
if mibBuilder.loadTexts:
    cvForwNeighborAge.setUnits("seconds")
if mibBuilder.loadTexts:
    cvForwNeighborAge.setDescription("The age of the entry, in seconds. The value -1 indicates not applicable, for RTP Version 0 neighbors on WAN interfaces, when the interface is configured for delta-only updates.")
_CvForwNeighborMetric_Type = VinesMetric
_CvForwNeighborMetric_Object = MibTableColumn
cvForwNeighborMetric = _CvForwNeighborMetric_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 4, 1, 8),
    _CvForwNeighborMetric_Type()
)
cvForwNeighborMetric.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwNeighborMetric.setStatus("current")
if mibBuilder.loadTexts:
    cvForwNeighborMetric.setUnits("milleseconds")
if mibBuilder.loadTexts:
    cvForwNeighborMetric.setDescription("The expected one-way delay to send a message to this neighbor.")
_CvForwNeighborUses_Type = Counter32
_CvForwNeighborUses_Object = MibTableColumn
cvForwNeighborUses = _CvForwNeighborUses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 4, 1, 9),
    _CvForwNeighborUses_Type()
)
cvForwNeighborUses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwNeighborUses.setStatus("current")
if mibBuilder.loadTexts:
    cvForwNeighborUses.setDescription("For all cvForwNeighborSource values but 'manualRoute', the number of times the path has been used to forward a message. For a 'manualRoute', the number of static routes that use this neighbor as their first hop.")
_CvForwRouteRouterCount_Type = Gauge32
_CvForwRouteRouterCount_Object = MibScalar
cvForwRouteRouterCount = _CvForwRouteRouterCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 5),
    _CvForwRouteRouterCount_Type()
)
cvForwRouteRouterCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwRouteRouterCount.setStatus("current")
if mibBuilder.loadTexts:
    cvForwRouteRouterCount.setDescription("The number of routers (servers) in the route table, cvForwRouteTable.")
_CvForwRouteRouteCount_Type = Gauge32
_CvForwRouteRouteCount_Object = MibScalar
cvForwRouteRouteCount = _CvForwRouteRouteCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 6),
    _CvForwRouteRouteCount_Type()
)
cvForwRouteRouteCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwRouteRouteCount.setStatus("current")
if mibBuilder.loadTexts:
    cvForwRouteRouteCount.setDescription("The number of routes in the route table, cvForwRouteTable.")
_CvForwRouteVersion_Type = Integer32
_CvForwRouteVersion_Object = MibScalar
cvForwRouteVersion = _CvForwRouteVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 7),
    _CvForwRouteVersion_Type()
)
cvForwRouteVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwRouteVersion.setStatus("current")
if mibBuilder.loadTexts:
    cvForwRouteVersion.setDescription("The version number of the route table, cvForwRouteTable, incremented each time a route or server (router) is added or deleted.")
_CvForwRouteUpdateCountdown_Type = Gauge32
_CvForwRouteUpdateCountdown_Object = MibScalar
cvForwRouteUpdateCountdown = _CvForwRouteUpdateCountdown_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 8),
    _CvForwRouteUpdateCountdown_Type()
)
cvForwRouteUpdateCountdown.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwRouteUpdateCountdown.setStatus("current")
if mibBuilder.loadTexts:
    cvForwRouteUpdateCountdown.setUnits("seconds")
if mibBuilder.loadTexts:
    cvForwRouteUpdateCountdown.setDescription("The number of seconds until the next routing update.")
_CvForwRouteTable_Object = MibTable
cvForwRouteTable = _CvForwRouteTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 9)
)
if mibBuilder.loadTexts:
    cvForwRouteTable.setStatus("current")
if mibBuilder.loadTexts:
    cvForwRouteTable.setDescription("A table of information about routes from this router to other VINES networks.")
_CvForwRouteEntry_Object = MibTableRow
cvForwRouteEntry = _CvForwRouteEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 9, 1)
)
cvForwRouteEntry.setIndexNames(
    (0, "CISCO-VINES-MIB", "cvForwRouteNetworkNumber"),
    (0, "CISCO-VINES-MIB", "cvForwRouteNeighborNetwork"),
)
if mibBuilder.loadTexts:
    cvForwRouteEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvForwRouteEntry.setDescription("Information about a route from this router to a remote VINES network.")
_CvForwRouteNetworkNumber_Type = VinesNetworkNumber
_CvForwRouteNetworkNumber_Object = MibTableColumn
cvForwRouteNetworkNumber = _CvForwRouteNetworkNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 9, 1, 1),
    _CvForwRouteNetworkNumber_Type()
)
cvForwRouteNetworkNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvForwRouteNetworkNumber.setStatus("current")
if mibBuilder.loadTexts:
    cvForwRouteNetworkNumber.setDescription("The remote network's VINES network number.")
_CvForwRouteNeighborNetwork_Type = VinesNetworkNumber
_CvForwRouteNeighborNetwork_Object = MibTableColumn
cvForwRouteNeighborNetwork = _CvForwRouteNeighborNetwork_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 9, 1, 2),
    _CvForwRouteNeighborNetwork_Type()
)
cvForwRouteNeighborNetwork.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvForwRouteNeighborNetwork.setStatus("current")
if mibBuilder.loadTexts:
    cvForwRouteNeighborNetwork.setDescription("The network part of the VINES internetwork address of the neighbor that is the next hop to the remote network. Since the neighbor is a router by definition, its host number is 1.")


class _CvForwRouteSource_Type(Integer32):
    """Custom type cvForwRouteSource based on Integer32"""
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
        *(("unrecognized", 1),
          ("self", 2),
          ("rtpRedirect", 3),
          ("rtpUpdate", 4),
          ("manualRoute", 5),
          ("igrp", 6),
          ("test", 7))
    )


_CvForwRouteSource_Type.__name__ = "Integer32"
_CvForwRouteSource_Object = MibTableColumn
cvForwRouteSource = _CvForwRouteSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 9, 1, 3),
    _CvForwRouteSource_Type()
)
cvForwRouteSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwRouteSource.setStatus("current")
if mibBuilder.loadTexts:
    cvForwRouteSource.setDescription("The source of this entry.")


class _CvForwRouteRtpVersion_Type(Integer32):
    """Custom type cvForwRouteRtpVersion based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CvForwRouteRtpVersion_Type.__name__ = "Integer32"
_CvForwRouteRtpVersion_Object = MibTableColumn
cvForwRouteRtpVersion = _CvForwRouteRtpVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 9, 1, 4),
    _CvForwRouteRtpVersion_Type()
)
cvForwRouteRtpVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwRouteRtpVersion.setStatus("current")
if mibBuilder.loadTexts:
    cvForwRouteRtpVersion.setDescription("The version of RTP through which the entry was learned.")
_CvForwRouteUseNext_Type = TruthValue
_CvForwRouteUseNext_Object = MibTableColumn
cvForwRouteUseNext = _CvForwRouteUseNext_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 9, 1, 5),
    _CvForwRouteUseNext_Type()
)
cvForwRouteUseNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwRouteUseNext.setStatus("current")
if mibBuilder.loadTexts:
    cvForwRouteUseNext.setDescription("Whether this route is the one to use next to get to the remote network.")
_CvForwRouteForwardBroadcast_Type = TruthValue
_CvForwRouteForwardBroadcast_Object = MibTableColumn
cvForwRouteForwardBroadcast = _CvForwRouteForwardBroadcast_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 9, 1, 6),
    _CvForwRouteForwardBroadcast_Type()
)
cvForwRouteForwardBroadcast.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwRouteForwardBroadcast.setStatus("current")
if mibBuilder.loadTexts:
    cvForwRouteForwardBroadcast.setDescription("Whether this route will be used to forward a broadcast from a serverless network.")
_CvForwRouteSuppress_Type = TruthValue
_CvForwRouteSuppress_Object = MibTableColumn
cvForwRouteSuppress = _CvForwRouteSuppress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 9, 1, 7),
    _CvForwRouteSuppress_Type()
)
cvForwRouteSuppress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwRouteSuppress.setStatus("current")
if mibBuilder.loadTexts:
    cvForwRouteSuppress.setDescription("Whether this route is temporarily being suppressed as normal operation before eventually advertising it.")
_CvForwRouteLoadShareEligible_Type = TruthValue
_CvForwRouteLoadShareEligible_Object = MibTableColumn
cvForwRouteLoadShareEligible = _CvForwRouteLoadShareEligible_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 9, 1, 8),
    _CvForwRouteLoadShareEligible_Type()
)
cvForwRouteLoadShareEligible.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwRouteLoadShareEligible.setStatus("current")
if mibBuilder.loadTexts:
    cvForwRouteLoadShareEligible.setDescription("Whether this route is eligible for load sharing because its metric is equal to the best metric for the same neighbor.")


class _CvForwRouteAge_Type(Integer32):
    """Custom type cvForwRouteAge based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 65535),
    )


_CvForwRouteAge_Type.__name__ = "Integer32"
_CvForwRouteAge_Object = MibTableColumn
cvForwRouteAge = _CvForwRouteAge_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 9, 1, 9),
    _CvForwRouteAge_Type()
)
cvForwRouteAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwRouteAge.setStatus("current")
if mibBuilder.loadTexts:
    cvForwRouteAge.setUnits("seconds")
if mibBuilder.loadTexts:
    cvForwRouteAge.setDescription("The age of the entry, in seconds. The value -1 indicates not applicable, for RTP Version 0 neighbors on WAN interfaces, when the interface is configured for delta-only updates.")
_CvForwRouteMetric_Type = VinesMetric
_CvForwRouteMetric_Object = MibTableColumn
cvForwRouteMetric = _CvForwRouteMetric_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 9, 1, 10),
    _CvForwRouteMetric_Type()
)
cvForwRouteMetric.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwRouteMetric.setStatus("current")
if mibBuilder.loadTexts:
    cvForwRouteMetric.setUnits("milleseconds")
if mibBuilder.loadTexts:
    cvForwRouteMetric.setDescription("The expected one-way delay to send a message on this route.")
_CvForwRouteUses_Type = Counter32
_CvForwRouteUses_Object = MibTableColumn
cvForwRouteUses = _CvForwRouteUses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 2, 9, 1, 11),
    _CvForwRouteUses_Type()
)
cvForwRouteUses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvForwRouteUses.setStatus("current")
if mibBuilder.loadTexts:
    cvForwRouteUses.setDescription("The number of times the route has been used to forward a message.")
_CvTotal_ObjectIdentity = ObjectIdentity
cvTotal = _CvTotal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3)
)
_CvTotalInputPackets_Type = Counter32
_CvTotalInputPackets_Object = MibScalar
cvTotalInputPackets = _CvTotalInputPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 1),
    _CvTotalInputPackets_Type()
)
cvTotalInputPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalInputPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalInputPackets.setDescription("Total count of number of VINES input packets.")
_CvTotalOutputPackets_Type = Counter32
_CvTotalOutputPackets_Object = MibScalar
cvTotalOutputPackets = _CvTotalOutputPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 2),
    _CvTotalOutputPackets_Type()
)
cvTotalOutputPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalOutputPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalOutputPackets.setDescription("Total count of number of VINES output packets.")
_CvTotalLocalDestPackets_Type = Counter32
_CvTotalLocalDestPackets_Object = MibScalar
cvTotalLocalDestPackets = _CvTotalLocalDestPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 3),
    _CvTotalLocalDestPackets_Type()
)
cvTotalLocalDestPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalLocalDestPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalLocalDestPackets.setDescription("Total count of VINES input packets for this host.")
_CvTotalForwardedPackets_Type = Counter32
_CvTotalForwardedPackets_Object = MibScalar
cvTotalForwardedPackets = _CvTotalForwardedPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 4),
    _CvTotalForwardedPackets_Type()
)
cvTotalForwardedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalForwardedPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalForwardedPackets.setDescription("Total count of number of VINES packets forwarded.")
_CvTotalBroadcastInPackets_Type = Counter32
_CvTotalBroadcastInPackets_Object = MibScalar
cvTotalBroadcastInPackets = _CvTotalBroadcastInPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 5),
    _CvTotalBroadcastInPackets_Type()
)
cvTotalBroadcastInPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalBroadcastInPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalBroadcastInPackets.setDescription("Total count of number of VINES input broadcast packets.")
_CvTotalBroadcastOutPackets_Type = Counter32
_CvTotalBroadcastOutPackets_Object = MibScalar
cvTotalBroadcastOutPackets = _CvTotalBroadcastOutPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 6),
    _CvTotalBroadcastOutPackets_Type()
)
cvTotalBroadcastOutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalBroadcastOutPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalBroadcastOutPackets.setDescription("Total count of number of VINES output broadcast packets.")
_CvTotalBroadcastForwardPackets_Type = Counter32
_CvTotalBroadcastForwardPackets_Object = MibScalar
cvTotalBroadcastForwardPackets = _CvTotalBroadcastForwardPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 7),
    _CvTotalBroadcastForwardPackets_Type()
)
cvTotalBroadcastForwardPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalBroadcastForwardPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalBroadcastForwardPackets.setDescription("Total count of number of VINES broadcast packets forwarded.")
_CvTotalLanOnlyPackets_Type = Counter32
_CvTotalLanOnlyPackets_Object = MibScalar
cvTotalLanOnlyPackets = _CvTotalLanOnlyPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 8),
    _CvTotalLanOnlyPackets_Type()
)
cvTotalLanOnlyPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalLanOnlyPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalLanOnlyPackets.setDescription("Total count of number of VINES broadcast packets not forwarded to all interfaces because the LAN ONLY bit was set.")
_CvTotalNotOver4800Packets_Type = Counter32
_CvTotalNotOver4800Packets_Object = MibScalar
cvTotalNotOver4800Packets = _CvTotalNotOver4800Packets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 9),
    _CvTotalNotOver4800Packets_Type()
)
cvTotalNotOver4800Packets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalNotOver4800Packets.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalNotOver4800Packets.setDescription("Total count of number of VINES broadcast packets not forwarded to all interfaces because the OVER 4800 BPS bit was set.")
_CvTotalNoChargesPackets_Type = Counter32
_CvTotalNoChargesPackets_Object = MibScalar
cvTotalNoChargesPackets = _CvTotalNoChargesPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 10),
    _CvTotalNoChargesPackets_Type()
)
cvTotalNoChargesPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalNoChargesPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalNoChargesPackets.setDescription("Total count of number of VINES broadcast packets not forwarded to all interfaces because the NO CHARGES only bit was set.")
_CvTotalFormatErrors_Type = Counter32
_CvTotalFormatErrors_Object = MibScalar
cvTotalFormatErrors = _CvTotalFormatErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 11),
    _CvTotalFormatErrors_Type()
)
cvTotalFormatErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalFormatErrors.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalFormatErrors.setDescription("Total count of number of VINES input packets with header errors.")
_CvTotalChecksumErrors_Type = Counter32
_CvTotalChecksumErrors_Object = MibScalar
cvTotalChecksumErrors = _CvTotalChecksumErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 12),
    _CvTotalChecksumErrors_Type()
)
cvTotalChecksumErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalChecksumErrors.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalChecksumErrors.setDescription("Total count of number of VINES input packets with checksum errors.")
_CvTotalHopCountsExceeded_Type = Counter32
_CvTotalHopCountsExceeded_Object = MibScalar
cvTotalHopCountsExceeded = _CvTotalHopCountsExceeded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 13),
    _CvTotalHopCountsExceeded_Type()
)
cvTotalHopCountsExceeded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalHopCountsExceeded.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalHopCountsExceeded.setDescription("Total count of number of VINES input packets that have exceeded the maximum hop count.")
_CvTotalNoRouteDrops_Type = Counter32
_CvTotalNoRouteDrops_Object = MibScalar
cvTotalNoRouteDrops = _CvTotalNoRouteDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 14),
    _CvTotalNoRouteDrops_Type()
)
cvTotalNoRouteDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalNoRouteDrops.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalNoRouteDrops.setDescription("Total count of number of VINES packets dropped due to no route.")
_CvTotalEncapsFailedDrops_Type = Counter32
_CvTotalEncapsFailedDrops_Object = MibScalar
cvTotalEncapsFailedDrops = _CvTotalEncapsFailedDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 15),
    _CvTotalEncapsFailedDrops_Type()
)
cvTotalEncapsFailedDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalEncapsFailedDrops.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalEncapsFailedDrops.setDescription("Total count of number of VINES packets dropped due to output encapsulation failed.")
_CvTotalUnknownPackets_Type = Counter32
_CvTotalUnknownPackets_Object = MibScalar
cvTotalUnknownPackets = _CvTotalUnknownPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 16),
    _CvTotalUnknownPackets_Type()
)
cvTotalUnknownPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalUnknownPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalUnknownPackets.setDescription("Total count of number of unknown VINES input packets.")
_CvTotalIcpInPackets_Type = Counter32
_CvTotalIcpInPackets_Object = MibScalar
cvTotalIcpInPackets = _CvTotalIcpInPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 17),
    _CvTotalIcpInPackets_Type()
)
cvTotalIcpInPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalIcpInPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalIcpInPackets.setDescription("Total count of number of VINES ICP packets received.")
_CvTotalIcpOutPackets_Type = Counter32
_CvTotalIcpOutPackets_Object = MibScalar
cvTotalIcpOutPackets = _CvTotalIcpOutPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 18),
    _CvTotalIcpOutPackets_Type()
)
cvTotalIcpOutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalIcpOutPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalIcpOutPackets.setDescription("Total count of number of VINES ICP packets generated.")
_CvTotalMetricOutPackets_Type = Counter32
_CvTotalMetricOutPackets_Object = MibScalar
cvTotalMetricOutPackets = _CvTotalMetricOutPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 19),
    _CvTotalMetricOutPackets_Type()
)
cvTotalMetricOutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalMetricOutPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalMetricOutPackets.setDescription("Total count of number of VINES ICP Metric Notification packets generated.")
_CvTotalMacEchoInPackets_Type = Counter32
_CvTotalMacEchoInPackets_Object = MibScalar
cvTotalMacEchoInPackets = _CvTotalMacEchoInPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 20),
    _CvTotalMacEchoInPackets_Type()
)
cvTotalMacEchoInPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalMacEchoInPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalMacEchoInPackets.setDescription("Total count of number of VINES MAC level Echo packets received.")
_CvTotalMacEchoOutPackets_Type = Counter32
_CvTotalMacEchoOutPackets_Object = MibScalar
cvTotalMacEchoOutPackets = _CvTotalMacEchoOutPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 21),
    _CvTotalMacEchoOutPackets_Type()
)
cvTotalMacEchoOutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalMacEchoOutPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalMacEchoOutPackets.setDescription("Total count of number of VINES MAC level Echo packets generated.")
_CvTotalEchoInPackets_Type = Counter32
_CvTotalEchoInPackets_Object = MibScalar
cvTotalEchoInPackets = _CvTotalEchoInPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 22),
    _CvTotalEchoInPackets_Type()
)
cvTotalEchoInPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalEchoInPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalEchoInPackets.setDescription("Total count of number of VINES Echo packets received.")
_CvTotalEchoOutPackets_Type = Counter32
_CvTotalEchoOutPackets_Object = MibScalar
cvTotalEchoOutPackets = _CvTotalEchoOutPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 23),
    _CvTotalEchoOutPackets_Type()
)
cvTotalEchoOutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalEchoOutPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalEchoOutPackets.setDescription("Total count of number of VINES Echo packets generated.")
_CvTotalProxyOutPackets_Type = Counter32
_CvTotalProxyOutPackets_Object = MibScalar
cvTotalProxyOutPackets = _CvTotalProxyOutPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 24),
    _CvTotalProxyOutPackets_Type()
)
cvTotalProxyOutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalProxyOutPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalProxyOutPackets.setDescription("Total count of proxy packets sent.")
_CvTotalProxyReplyOutPackets_Type = Counter32
_CvTotalProxyReplyOutPackets_Object = MibScalar
cvTotalProxyReplyOutPackets = _CvTotalProxyReplyOutPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 3, 25),
    _CvTotalProxyReplyOutPackets_Type()
)
cvTotalProxyReplyOutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvTotalProxyReplyOutPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvTotalProxyReplyOutPackets.setDescription("Total count of responses to proxy packets.")
_CvInterface_ObjectIdentity = ObjectIdentity
cvInterface = _CvInterface_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4)
)
_CvIfConfigTable_Object = MibTable
cvIfConfigTable = _CvIfConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cvIfConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cvIfConfigTable.setDescription("VINES interface configuration table.")
_CvIfConfigEntry_Object = MibTableRow
cvIfConfigEntry = _CvIfConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 1, 1)
)
cvIfConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cvIfConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvIfConfigEntry.setDescription("VINES interface configuration table entry.")
_CvIfConfigMetric_Type = VinesMetric
_CvIfConfigMetric_Object = MibTableColumn
cvIfConfigMetric = _CvIfConfigMetric_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 1, 1, 1),
    _CvIfConfigMetric_Type()
)
cvIfConfigMetric.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfConfigMetric.setStatus("current")
if mibBuilder.loadTexts:
    cvIfConfigMetric.setDescription("VINES protocol metric value.")


class _CvIfConfigEncapsulation_Type(Integer32):
    """Custom type cvIfConfigEncapsulation based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("arpa", 1),
          ("tokenRing", 2),
          ("snap", 3))
    )


_CvIfConfigEncapsulation_Type.__name__ = "Integer32"
_CvIfConfigEncapsulation_Object = MibTableColumn
cvIfConfigEncapsulation = _CvIfConfigEncapsulation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 1, 1, 2),
    _CvIfConfigEncapsulation_Type()
)
cvIfConfigEncapsulation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfConfigEncapsulation.setStatus("current")
if mibBuilder.loadTexts:
    cvIfConfigEncapsulation.setDescription("VINES protocol default encapsulation")
_CvIfConfigAccesslist_Type = Integer32
_CvIfConfigAccesslist_Object = MibTableColumn
cvIfConfigAccesslist = _CvIfConfigAccesslist_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 1, 1, 3),
    _CvIfConfigAccesslist_Type()
)
cvIfConfigAccesslist.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfConfigAccesslist.setStatus("current")
if mibBuilder.loadTexts:
    cvIfConfigAccesslist.setDescription("VINES protocol outgoing access list number.")


class _CvIfConfigPropagate_Type(Integer32):
    """Custom type cvIfConfigPropagate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("never", 1),
          ("always", 2),
          ("dynamic", 3))
    )


_CvIfConfigPropagate_Type.__name__ = "Integer32"
_CvIfConfigPropagate_Object = MibTableColumn
cvIfConfigPropagate = _CvIfConfigPropagate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 1, 1, 4),
    _CvIfConfigPropagate_Type()
)
cvIfConfigPropagate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfConfigPropagate.setStatus("current")
if mibBuilder.loadTexts:
    cvIfConfigPropagate.setDescription("VINES protocol propagation control.")


class _CvIfConfigArpEnabled_Type(Integer32):
    """Custom type cvIfConfigArpEnabled based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("never", 1),
          ("always", 2),
          ("dynamic", 3))
    )


_CvIfConfigArpEnabled_Type.__name__ = "Integer32"
_CvIfConfigArpEnabled_Object = MibTableColumn
cvIfConfigArpEnabled = _CvIfConfigArpEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 1, 1, 5),
    _CvIfConfigArpEnabled_Type()
)
cvIfConfigArpEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfConfigArpEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cvIfConfigArpEnabled.setDescription("VINES protocol arp replies enabled.")


class _CvIfConfigServerless_Type(Integer32):
    """Custom type cvIfConfigServerless based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("never", 1),
          ("dynamic", 2),
          ("always", 3),
          ("alwaysBroadcast", 4))
    )


_CvIfConfigServerless_Type.__name__ = "Integer32"
_CvIfConfigServerless_Object = MibTableColumn
cvIfConfigServerless = _CvIfConfigServerless_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 1, 1, 6),
    _CvIfConfigServerless_Type()
)
cvIfConfigServerless.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfConfigServerless.setStatus("current")
if mibBuilder.loadTexts:
    cvIfConfigServerless.setDescription("VINES protocol serverless support enabled.")
_CvIfConfigRedirectInterval_Type = Integer32
_CvIfConfigRedirectInterval_Object = MibTableColumn
cvIfConfigRedirectInterval = _CvIfConfigRedirectInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 1, 1, 7),
    _CvIfConfigRedirectInterval_Type()
)
cvIfConfigRedirectInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfConfigRedirectInterval.setStatus("current")
if mibBuilder.loadTexts:
    cvIfConfigRedirectInterval.setUnits("milleseconds")
if mibBuilder.loadTexts:
    cvIfConfigRedirectInterval.setDescription("VINES protocol redirect interval (in ms).")
_CvIfConfigSplitDisabled_Type = TruthValue
_CvIfConfigSplitDisabled_Object = MibTableColumn
cvIfConfigSplitDisabled = _CvIfConfigSplitDisabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 1, 1, 8),
    _CvIfConfigSplitDisabled_Type()
)
cvIfConfigSplitDisabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfConfigSplitDisabled.setStatus("current")
if mibBuilder.loadTexts:
    cvIfConfigSplitDisabled.setDescription("VINES protocol split horizon disabled")
_CvIfConfigLineup_Type = TruthValue
_CvIfConfigLineup_Object = MibTableColumn
cvIfConfigLineup = _CvIfConfigLineup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 1, 1, 9),
    _CvIfConfigLineup_Type()
)
cvIfConfigLineup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfConfigLineup.setStatus("current")
if mibBuilder.loadTexts:
    cvIfConfigLineup.setDescription("VINES protocol line up/down.")
_CvIfConfigFastokay_Type = TruthValue
_CvIfConfigFastokay_Object = MibTableColumn
cvIfConfigFastokay = _CvIfConfigFastokay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 1, 1, 10),
    _CvIfConfigFastokay_Type()
)
cvIfConfigFastokay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfConfigFastokay.setStatus("current")
if mibBuilder.loadTexts:
    cvIfConfigFastokay.setDescription("VINES protocol fast switching supported.")
_CvIfConfigRouteCache_Type = TruthValue
_CvIfConfigRouteCache_Object = MibTableColumn
cvIfConfigRouteCache = _CvIfConfigRouteCache_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 1, 1, 11),
    _CvIfConfigRouteCache_Type()
)
cvIfConfigRouteCache.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfConfigRouteCache.setStatus("current")
if mibBuilder.loadTexts:
    cvIfConfigRouteCache.setDescription("VINES protocol fast switching requested")
_CvIfConfigInputRouterFilter_Type = Integer32
_CvIfConfigInputRouterFilter_Object = MibTableColumn
cvIfConfigInputRouterFilter = _CvIfConfigInputRouterFilter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 1, 1, 12),
    _CvIfConfigInputRouterFilter_Type()
)
cvIfConfigInputRouterFilter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfConfigInputRouterFilter.setStatus("current")
if mibBuilder.loadTexts:
    cvIfConfigInputRouterFilter.setDescription("VINES protocol filter on received routing information source address.")
_CvIfConfigInputNetworkFilter_Type = Integer32
_CvIfConfigInputNetworkFilter_Object = MibTableColumn
cvIfConfigInputNetworkFilter = _CvIfConfigInputNetworkFilter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 1, 1, 13),
    _CvIfConfigInputNetworkFilter_Type()
)
cvIfConfigInputNetworkFilter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfConfigInputNetworkFilter.setStatus("current")
if mibBuilder.loadTexts:
    cvIfConfigInputNetworkFilter.setDescription("VINES protocol filter on received routing information content.")
_CvIfConfigOutputNetworkFilter_Type = Integer32
_CvIfConfigOutputNetworkFilter_Object = MibTableColumn
cvIfConfigOutputNetworkFilter = _CvIfConfigOutputNetworkFilter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 1, 1, 14),
    _CvIfConfigOutputNetworkFilter_Type()
)
cvIfConfigOutputNetworkFilter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfConfigOutputNetworkFilter.setStatus("current")
if mibBuilder.loadTexts:
    cvIfConfigOutputNetworkFilter.setDescription("VINES protocol filter on transmitted routing information content.")
_CvIfCountInTable_Object = MibTable
cvIfCountInTable = _CvIfCountInTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cvIfCountInTable.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInTable.setDescription("VINES interface input counter table.")
_CvIfCountInEntry_Object = MibTableRow
cvIfCountInEntry = _CvIfCountInEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1)
)
cvIfCountInEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cvIfCountInEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInEntry.setDescription("VINES interface input counter table entry.")
_CvIfCountInNotEnabledDrops_Type = Counter32
_CvIfCountInNotEnabledDrops_Object = MibTableColumn
cvIfCountInNotEnabledDrops = _CvIfCountInNotEnabledDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 1),
    _CvIfCountInNotEnabledDrops_Type()
)
cvIfCountInNotEnabledDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInNotEnabledDrops.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInNotEnabledDrops.setDescription("VINES protocol count of input packets discarded because interface not configured.")
_CvIfCountInFormatErrors_Type = Counter32
_CvIfCountInFormatErrors_Object = MibTableColumn
cvIfCountInFormatErrors = _CvIfCountInFormatErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 2),
    _CvIfCountInFormatErrors_Type()
)
cvIfCountInFormatErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInFormatErrors.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInFormatErrors.setDescription("VINES protocol count of input packets with format errors.")
_CvIfCountInLocalDestPackets_Type = Counter32
_CvIfCountInLocalDestPackets_Object = MibTableColumn
cvIfCountInLocalDestPackets = _CvIfCountInLocalDestPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 3),
    _CvIfCountInLocalDestPackets_Type()
)
cvIfCountInLocalDestPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInLocalDestPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInLocalDestPackets.setDescription("VINES protocol count of input packets destined for this router.")
_CvIfCountInBroadcastPackets_Type = Counter32
_CvIfCountInBroadcastPackets_Object = MibTableColumn
cvIfCountInBroadcastPackets = _CvIfCountInBroadcastPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 4),
    _CvIfCountInBroadcastPackets_Type()
)
cvIfCountInBroadcastPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInBroadcastPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInBroadcastPackets.setDescription("VINES protocol input broadcast count.")
_CvIfCountInForwardedPackets_Type = Counter32
_CvIfCountInForwardedPackets_Object = MibTableColumn
cvIfCountInForwardedPackets = _CvIfCountInForwardedPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 5),
    _CvIfCountInForwardedPackets_Type()
)
cvIfCountInForwardedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInForwardedPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInForwardedPackets.setDescription("VINES protocol count of input packets forwarded to another interface.")
_CvIfCountInNoRouteDrops_Type = Counter32
_CvIfCountInNoRouteDrops_Object = MibTableColumn
cvIfCountInNoRouteDrops = _CvIfCountInNoRouteDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 6),
    _CvIfCountInNoRouteDrops_Type()
)
cvIfCountInNoRouteDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInNoRouteDrops.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInNoRouteDrops.setDescription("VINES protocol count of input packets dropped because there was no route to the destination.")
_CvIfCountInZeroHopCountDrops_Type = Counter32
_CvIfCountInZeroHopCountDrops_Object = MibTableColumn
cvIfCountInZeroHopCountDrops = _CvIfCountInZeroHopCountDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 7),
    _CvIfCountInZeroHopCountDrops_Type()
)
cvIfCountInZeroHopCountDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInZeroHopCountDrops.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInZeroHopCountDrops.setDescription("VINES protocol count of input packets dropped due to a zero hop count.")
_CvIfCountInChecksumErrors_Type = Counter32
_CvIfCountInChecksumErrors_Object = MibTableColumn
cvIfCountInChecksumErrors = _CvIfCountInChecksumErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 8),
    _CvIfCountInChecksumErrors_Type()
)
cvIfCountInChecksumErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInChecksumErrors.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInChecksumErrors.setDescription("VINES protocol count of input packets with checksum errors.")
_CvIfCountInArpQueryRequests_Type = Counter32
_CvIfCountInArpQueryRequests_Object = MibTableColumn
cvIfCountInArpQueryRequests = _CvIfCountInArpQueryRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 9),
    _CvIfCountInArpQueryRequests_Type()
)
cvIfCountInArpQueryRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInArpQueryRequests.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInArpQueryRequests.setDescription("VINES protocol count of input ARP Query Request messages.")
_CvIfCountInArpQueryResponses_Type = Counter32
_CvIfCountInArpQueryResponses_Object = MibTableColumn
cvIfCountInArpQueryResponses = _CvIfCountInArpQueryResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 10),
    _CvIfCountInArpQueryResponses_Type()
)
cvIfCountInArpQueryResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInArpQueryResponses.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInArpQueryResponses.setDescription("VINES protocol count of input ARP Query Response messages.")
_CvIfCountInArpAssignmentRequests_Type = Counter32
_CvIfCountInArpAssignmentRequests_Object = MibTableColumn
cvIfCountInArpAssignmentRequests = _CvIfCountInArpAssignmentRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 11),
    _CvIfCountInArpAssignmentRequests_Type()
)
cvIfCountInArpAssignmentRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInArpAssignmentRequests.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInArpAssignmentRequests.setDescription("VINES protocol count of input ARP Assignment Request messages.")
_CvIfCountInArpAssignmentResponses_Type = Counter32
_CvIfCountInArpAssignmentResponses_Object = MibTableColumn
cvIfCountInArpAssignmentResponses = _CvIfCountInArpAssignmentResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 12),
    _CvIfCountInArpAssignmentResponses_Type()
)
cvIfCountInArpAssignmentResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInArpAssignmentResponses.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInArpAssignmentResponses.setDescription("VINES protocol count of input ARP Assignment Response messages.")
_CvIfCountInArpIllegalMessages_Type = Counter32
_CvIfCountInArpIllegalMessages_Object = MibTableColumn
cvIfCountInArpIllegalMessages = _CvIfCountInArpIllegalMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 13),
    _CvIfCountInArpIllegalMessages_Type()
)
cvIfCountInArpIllegalMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInArpIllegalMessages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInArpIllegalMessages.setDescription("VINES protocol count of input illegal ARP messages.")
_CvIfCountInIcpErrorMessages_Type = Counter32
_CvIfCountInIcpErrorMessages_Object = MibTableColumn
cvIfCountInIcpErrorMessages = _CvIfCountInIcpErrorMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 14),
    _CvIfCountInIcpErrorMessages_Type()
)
cvIfCountInIcpErrorMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInIcpErrorMessages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInIcpErrorMessages.setDescription("VINES protocol count of input ICP error messages.")
_CvIfCountInIcpMetricMessages_Type = Counter32
_CvIfCountInIcpMetricMessages_Object = MibTableColumn
cvIfCountInIcpMetricMessages = _CvIfCountInIcpMetricMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 15),
    _CvIfCountInIcpMetricMessages_Type()
)
cvIfCountInIcpMetricMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInIcpMetricMessages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInIcpMetricMessages.setDescription("VINES protocol count of input ICP metric messages.")
_CvIfCountInIcpIllegalMessages_Type = Counter32
_CvIfCountInIcpIllegalMessages_Object = MibTableColumn
cvIfCountInIcpIllegalMessages = _CvIfCountInIcpIllegalMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 16),
    _CvIfCountInIcpIllegalMessages_Type()
)
cvIfCountInIcpIllegalMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInIcpIllegalMessages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInIcpIllegalMessages.setDescription("VINES protocol count of input illegal ICP messages.")
_CvIfCountInIpcMessages_Type = Counter32
_CvIfCountInIpcMessages_Object = MibTableColumn
cvIfCountInIpcMessages = _CvIfCountInIpcMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 17),
    _CvIfCountInIpcMessages_Type()
)
cvIfCountInIpcMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInIpcMessages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInIpcMessages.setDescription("VINES protocol count of input IPC messages.")
_CvIfCountInRtp0Messages_Type = Counter32
_CvIfCountInRtp0Messages_Object = MibTableColumn
cvIfCountInRtp0Messages = _CvIfCountInRtp0Messages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 18),
    _CvIfCountInRtp0Messages_Type()
)
cvIfCountInRtp0Messages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInRtp0Messages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInRtp0Messages.setDescription("VINES protocol count of input RTP type 0 messages.")
_CvIfCountInRtp1Messages_Type = Counter32
_CvIfCountInRtp1Messages_Object = MibTableColumn
cvIfCountInRtp1Messages = _CvIfCountInRtp1Messages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 19),
    _CvIfCountInRtp1Messages_Type()
)
cvIfCountInRtp1Messages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInRtp1Messages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInRtp1Messages.setDescription("VINES protocol count of input RTP Request messages.")
_CvIfCountInRtp2Messages_Type = Counter32
_CvIfCountInRtp2Messages_Object = MibTableColumn
cvIfCountInRtp2Messages = _CvIfCountInRtp2Messages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 20),
    _CvIfCountInRtp2Messages_Type()
)
cvIfCountInRtp2Messages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInRtp2Messages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInRtp2Messages.setDescription("VINES protocol count of input RTP type 2 messages.")
_CvIfCountInRtp3Messages_Type = Counter32
_CvIfCountInRtp3Messages_Object = MibTableColumn
cvIfCountInRtp3Messages = _CvIfCountInRtp3Messages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 21),
    _CvIfCountInRtp3Messages_Type()
)
cvIfCountInRtp3Messages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInRtp3Messages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInRtp3Messages.setDescription("VINES protocol count of input RTP type 3 messages.")
_CvIfCountInRtpUpdateMessages_Type = Counter32
_CvIfCountInRtpUpdateMessages_Object = MibTableColumn
cvIfCountInRtpUpdateMessages = _CvIfCountInRtpUpdateMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 22),
    _CvIfCountInRtpUpdateMessages_Type()
)
cvIfCountInRtpUpdateMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInRtpUpdateMessages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInRtpUpdateMessages.setDescription("VINES protocol count of input RTP Update messages.")
_CvIfCountInRtpResponseMessages_Type = Counter32
_CvIfCountInRtpResponseMessages_Object = MibTableColumn
cvIfCountInRtpResponseMessages = _CvIfCountInRtpResponseMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 23),
    _CvIfCountInRtpResponseMessages_Type()
)
cvIfCountInRtpResponseMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInRtpResponseMessages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInRtpResponseMessages.setDescription("VINES protocol count of input RTP Response messages.")
_CvIfCountInRtpRedirectMessages_Type = Counter32
_CvIfCountInRtpRedirectMessages_Object = MibTableColumn
cvIfCountInRtpRedirectMessages = _CvIfCountInRtpRedirectMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 24),
    _CvIfCountInRtpRedirectMessages_Type()
)
cvIfCountInRtpRedirectMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInRtpRedirectMessages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInRtpRedirectMessages.setDescription("VINES protocol count of input RTP Redirect messages.")
_CvIfCountInRtpIllegalMessages_Type = Counter32
_CvIfCountInRtpIllegalMessages_Object = MibTableColumn
cvIfCountInRtpIllegalMessages = _CvIfCountInRtpIllegalMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 25),
    _CvIfCountInRtpIllegalMessages_Type()
)
cvIfCountInRtpIllegalMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInRtpIllegalMessages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInRtpIllegalMessages.setDescription("VINES protocol count of input illegal RTP messages.")
_CvIfCountInSppMessages_Type = Counter32
_CvIfCountInSppMessages_Object = MibTableColumn
cvIfCountInSppMessages = _CvIfCountInSppMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 26),
    _CvIfCountInSppMessages_Type()
)
cvIfCountInSppMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInSppMessages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInSppMessages.setDescription("VINES protocol count of input SPP messages.")
_CvIfCountInIpUnknownProtocols_Type = Counter32
_CvIfCountInIpUnknownProtocols_Object = MibTableColumn
cvIfCountInIpUnknownProtocols = _CvIfCountInIpUnknownProtocols_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 27),
    _CvIfCountInIpUnknownProtocols_Type()
)
cvIfCountInIpUnknownProtocols.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInIpUnknownProtocols.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInIpUnknownProtocols.setDescription("VINES protocol count of input packets of unknown VINES protocols.")
_CvIfCountInIpcUnknownPorts_Type = Counter32
_CvIfCountInIpcUnknownPorts_Object = MibTableColumn
cvIfCountInIpcUnknownPorts = _CvIfCountInIpcUnknownPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 28),
    _CvIfCountInIpcUnknownPorts_Type()
)
cvIfCountInIpcUnknownPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInIpcUnknownPorts.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInIpcUnknownPorts.setDescription("VINES protocol count of input packets of unknown VINES IPC ports.")
_CvIfCountInBroadcastsHelpered_Type = Counter32
_CvIfCountInBroadcastsHelpered_Object = MibTableColumn
cvIfCountInBroadcastsHelpered = _CvIfCountInBroadcastsHelpered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 29),
    _CvIfCountInBroadcastsHelpered_Type()
)
cvIfCountInBroadcastsHelpered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInBroadcastsHelpered.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInBroadcastsHelpered.setDescription("VINES protocol count of input packets helpered to another server.")
_CvIfCountInBroadcastsForwarded_Type = Counter32
_CvIfCountInBroadcastsForwarded_Object = MibTableColumn
cvIfCountInBroadcastsForwarded = _CvIfCountInBroadcastsForwarded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 30),
    _CvIfCountInBroadcastsForwarded_Type()
)
cvIfCountInBroadcastsForwarded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInBroadcastsForwarded.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInBroadcastsForwarded.setDescription("VINES protocol input broadcast forwarded to other interface(s).")
_CvIfCountInBroadcastDuplicates_Type = Counter32
_CvIfCountInBroadcastDuplicates_Object = MibTableColumn
cvIfCountInBroadcastDuplicates = _CvIfCountInBroadcastDuplicates_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 31),
    _CvIfCountInBroadcastDuplicates_Type()
)
cvIfCountInBroadcastDuplicates.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInBroadcastDuplicates.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInBroadcastDuplicates.setDescription("VINES protocol input duplicate broadcast count.")
_CvIfCountInEchoPackets_Type = Counter32
_CvIfCountInEchoPackets_Object = MibTableColumn
cvIfCountInEchoPackets = _CvIfCountInEchoPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 32),
    _CvIfCountInEchoPackets_Type()
)
cvIfCountInEchoPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInEchoPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInEchoPackets.setDescription("VINES protocol count of input IPC echo messages.")
_CvIfCountInMacEchoPackets_Type = Counter32
_CvIfCountInMacEchoPackets_Object = MibTableColumn
cvIfCountInMacEchoPackets = _CvIfCountInMacEchoPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 33),
    _CvIfCountInMacEchoPackets_Type()
)
cvIfCountInMacEchoPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInMacEchoPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInMacEchoPackets.setDescription("VINES protocol count of input MAC layer echo frames.")
_CvIfCountInProxyReplyPackets_Type = Counter32
_CvIfCountInProxyReplyPackets_Object = MibTableColumn
cvIfCountInProxyReplyPackets = _CvIfCountInProxyReplyPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 2, 1, 34),
    _CvIfCountInProxyReplyPackets_Type()
)
cvIfCountInProxyReplyPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountInProxyReplyPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountInProxyReplyPackets.setDescription("VINES protocol count of responses to proxy packets.")
_CvIfCountOutTable_Object = MibTable
cvIfCountOutTable = _CvIfCountOutTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3)
)
if mibBuilder.loadTexts:
    cvIfCountOutTable.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutTable.setDescription("VINES interface output counter table.")
_CvIfCountOutEntry_Object = MibTableRow
cvIfCountOutEntry = _CvIfCountOutEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1)
)
cvIfCountOutEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cvIfCountOutEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutEntry.setDescription("VINES interface output counter table entry.")
_CvIfCountOutUnicastPackets_Type = Counter32
_CvIfCountOutUnicastPackets_Object = MibTableColumn
cvIfCountOutUnicastPackets = _CvIfCountOutUnicastPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 1),
    _CvIfCountOutUnicastPackets_Type()
)
cvIfCountOutUnicastPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutUnicastPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutUnicastPackets.setDescription("VINES protocol unicast packets generated.")
_CvIfCountOutBroadcastPackets_Type = Counter32
_CvIfCountOutBroadcastPackets_Object = MibTableColumn
cvIfCountOutBroadcastPackets = _CvIfCountOutBroadcastPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 2),
    _CvIfCountOutBroadcastPackets_Type()
)
cvIfCountOutBroadcastPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutBroadcastPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutBroadcastPackets.setDescription("VINES protocol broadcast packets generated.")
_CvIfCountOutForwardedPackets_Type = Counter32
_CvIfCountOutForwardedPackets_Object = MibTableColumn
cvIfCountOutForwardedPackets = _CvIfCountOutForwardedPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 3),
    _CvIfCountOutForwardedPackets_Type()
)
cvIfCountOutForwardedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutForwardedPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutForwardedPackets.setDescription("VINES protocol count of forwarded packets.")
_CvIfCountOutEncapsulationFailures_Type = Counter32
_CvIfCountOutEncapsulationFailures_Object = MibTableColumn
cvIfCountOutEncapsulationFailures = _CvIfCountOutEncapsulationFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 4),
    _CvIfCountOutEncapsulationFailures_Type()
)
cvIfCountOutEncapsulationFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutEncapsulationFailures.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutEncapsulationFailures.setDescription("VINES protocol output encapsulation failures.")
_CvIfCountOutAccessFailures_Type = Counter32
_CvIfCountOutAccessFailures_Object = MibTableColumn
cvIfCountOutAccessFailures = _CvIfCountOutAccessFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 5),
    _CvIfCountOutAccessFailures_Type()
)
cvIfCountOutAccessFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutAccessFailures.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutAccessFailures.setDescription("VINES protocol output access list failures.")
_CvIfCountOutDownFailures_Type = Counter32
_CvIfCountOutDownFailures_Object = MibTableColumn
cvIfCountOutDownFailures = _CvIfCountOutDownFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 6),
    _CvIfCountOutDownFailures_Type()
)
cvIfCountOutDownFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutDownFailures.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutDownFailures.setDescription("VINES protocol output interface down count.")
_CvIfCountOutPacketsNotBroadcastToSource_Type = Counter32
_CvIfCountOutPacketsNotBroadcastToSource_Object = MibTableColumn
cvIfCountOutPacketsNotBroadcastToSource = _CvIfCountOutPacketsNotBroadcastToSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 7),
    _CvIfCountOutPacketsNotBroadcastToSource_Type()
)
cvIfCountOutPacketsNotBroadcastToSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutPacketsNotBroadcastToSource.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutPacketsNotBroadcastToSource.setDescription("VINES protocol output broadcast not sent because interface leads back to the source.")
_CvIfCountOutPacketsNotBroadcastLanOnly_Type = Counter32
_CvIfCountOutPacketsNotBroadcastLanOnly_Object = MibTableColumn
cvIfCountOutPacketsNotBroadcastLanOnly = _CvIfCountOutPacketsNotBroadcastLanOnly_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 8),
    _CvIfCountOutPacketsNotBroadcastLanOnly_Type()
)
cvIfCountOutPacketsNotBroadcastLanOnly.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutPacketsNotBroadcastLanOnly.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutPacketsNotBroadcastLanOnly.setDescription("VINES protocol output broadcast not sent due to 'Lan Only' class.")
_CvIfCountOutPacketsNotBroadcastNotOver4800_Type = Counter32
_CvIfCountOutPacketsNotBroadcastNotOver4800_Object = MibTableColumn
cvIfCountOutPacketsNotBroadcastNotOver4800 = _CvIfCountOutPacketsNotBroadcastNotOver4800_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 9),
    _CvIfCountOutPacketsNotBroadcastNotOver4800_Type()
)
cvIfCountOutPacketsNotBroadcastNotOver4800.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutPacketsNotBroadcastNotOver4800.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutPacketsNotBroadcastNotOver4800.setDescription("VINES protocol output broadcast not sent due to 'High Speed' class.")
_CvIfCountOutPacketsNotBroadcastNoCharge_Type = Counter32
_CvIfCountOutPacketsNotBroadcastNoCharge_Object = MibTableColumn
cvIfCountOutPacketsNotBroadcastNoCharge = _CvIfCountOutPacketsNotBroadcastNoCharge_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 10),
    _CvIfCountOutPacketsNotBroadcastNoCharge_Type()
)
cvIfCountOutPacketsNotBroadcastNoCharge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutPacketsNotBroadcastNoCharge.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutPacketsNotBroadcastNoCharge.setDescription("VINES protocol output broadcast not sent due to 'No Charges' class.")
_CvIfCountOutBroadcastsForwarded_Type = Counter32
_CvIfCountOutBroadcastsForwarded_Object = MibTableColumn
cvIfCountOutBroadcastsForwarded = _CvIfCountOutBroadcastsForwarded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 11),
    _CvIfCountOutBroadcastsForwarded_Type()
)
cvIfCountOutBroadcastsForwarded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutBroadcastsForwarded.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutBroadcastsForwarded.setDescription("VINES protocol output broadcast forwarded from another interface.")
_CvIfCountOutBroadcastsHelpered_Type = Counter32
_CvIfCountOutBroadcastsHelpered_Object = MibTableColumn
cvIfCountOutBroadcastsHelpered = _CvIfCountOutBroadcastsHelpered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 12),
    _CvIfCountOutBroadcastsHelpered_Type()
)
cvIfCountOutBroadcastsHelpered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutBroadcastsHelpered.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutBroadcastsHelpered.setDescription("VINES protocol output broadcast helpered to a VINES server.")
_CvIfCountOutArpQueryRequests_Type = Counter32
_CvIfCountOutArpQueryRequests_Object = MibTableColumn
cvIfCountOutArpQueryRequests = _CvIfCountOutArpQueryRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 13),
    _CvIfCountOutArpQueryRequests_Type()
)
cvIfCountOutArpQueryRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutArpQueryRequests.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutArpQueryRequests.setDescription("VINES protocol count of output ARP Query Request messages.")
_CvIfCountOutArpQueryResponses_Type = Counter32
_CvIfCountOutArpQueryResponses_Object = MibTableColumn
cvIfCountOutArpQueryResponses = _CvIfCountOutArpQueryResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 14),
    _CvIfCountOutArpQueryResponses_Type()
)
cvIfCountOutArpQueryResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutArpQueryResponses.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutArpQueryResponses.setDescription("VINES protocol count of output ARP Query Response messages.")
_CvIfCountOutArpAssignmentRequests_Type = Counter32
_CvIfCountOutArpAssignmentRequests_Object = MibTableColumn
cvIfCountOutArpAssignmentRequests = _CvIfCountOutArpAssignmentRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 15),
    _CvIfCountOutArpAssignmentRequests_Type()
)
cvIfCountOutArpAssignmentRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutArpAssignmentRequests.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutArpAssignmentRequests.setDescription("VINES protocol count of output ARP Assignment Request messages.")
_CvIfCountOutArpAssignmentResponses_Type = Counter32
_CvIfCountOutArpAssignmentResponses_Object = MibTableColumn
cvIfCountOutArpAssignmentResponses = _CvIfCountOutArpAssignmentResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 16),
    _CvIfCountOutArpAssignmentResponses_Type()
)
cvIfCountOutArpAssignmentResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutArpAssignmentResponses.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutArpAssignmentResponses.setDescription("VINES protocol count of input ARP Assignment Response messages.")
_CvIfCountOutIcpErrorMessages_Type = Counter32
_CvIfCountOutIcpErrorMessages_Object = MibTableColumn
cvIfCountOutIcpErrorMessages = _CvIfCountOutIcpErrorMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 17),
    _CvIfCountOutIcpErrorMessages_Type()
)
cvIfCountOutIcpErrorMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutIcpErrorMessages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutIcpErrorMessages.setDescription("VINES protocol count of output IPC Error messages.")
_CvIfCountOutIcpMetricMessages_Type = Counter32
_CvIfCountOutIcpMetricMessages_Object = MibTableColumn
cvIfCountOutIcpMetricMessages = _CvIfCountOutIcpMetricMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 18),
    _CvIfCountOutIcpMetricMessages_Type()
)
cvIfCountOutIcpMetricMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutIcpMetricMessages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutIcpMetricMessages.setDescription("VINES protocol count of output IPC metric messages.")
_CvIfCountOutIpcMessages_Type = Counter32
_CvIfCountOutIpcMessages_Object = MibTableColumn
cvIfCountOutIpcMessages = _CvIfCountOutIpcMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 19),
    _CvIfCountOutIpcMessages_Type()
)
cvIfCountOutIpcMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutIpcMessages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutIpcMessages.setDescription("VINES protocol count of output ICP messages.")
_CvIfCountOutRtp0Messages_Type = Counter32
_CvIfCountOutRtp0Messages_Object = MibTableColumn
cvIfCountOutRtp0Messages = _CvIfCountOutRtp0Messages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 20),
    _CvIfCountOutRtp0Messages_Type()
)
cvIfCountOutRtp0Messages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutRtp0Messages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutRtp0Messages.setDescription("VINES protocol count of output RTP type 0 messages.")
_CvIfCountOutRtpRequestMessages_Type = Counter32
_CvIfCountOutRtpRequestMessages_Object = MibTableColumn
cvIfCountOutRtpRequestMessages = _CvIfCountOutRtpRequestMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 21),
    _CvIfCountOutRtpRequestMessages_Type()
)
cvIfCountOutRtpRequestMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutRtpRequestMessages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutRtpRequestMessages.setDescription("VINES protocol count of output RTP Request messages.")
_CvIfCountOutRtp2Messages_Type = Counter32
_CvIfCountOutRtp2Messages_Object = MibTableColumn
cvIfCountOutRtp2Messages = _CvIfCountOutRtp2Messages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 22),
    _CvIfCountOutRtp2Messages_Type()
)
cvIfCountOutRtp2Messages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutRtp2Messages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutRtp2Messages.setDescription("VINES protocol count of output RTP type 2 messages.")
_CvIfCountOutRtp3Messages_Type = Counter32
_CvIfCountOutRtp3Messages_Object = MibTableColumn
cvIfCountOutRtp3Messages = _CvIfCountOutRtp3Messages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 23),
    _CvIfCountOutRtp3Messages_Type()
)
cvIfCountOutRtp3Messages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutRtp3Messages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutRtp3Messages.setDescription("VINES protocol count of output RTP type 3 messages.")
_CvIfCountOutRtpUpdateMessages_Type = Counter32
_CvIfCountOutRtpUpdateMessages_Object = MibTableColumn
cvIfCountOutRtpUpdateMessages = _CvIfCountOutRtpUpdateMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 24),
    _CvIfCountOutRtpUpdateMessages_Type()
)
cvIfCountOutRtpUpdateMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutRtpUpdateMessages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutRtpUpdateMessages.setDescription("VINES protocol count of output RTP Update messages.")
_CvIfCountOutRtpResponseMessages_Type = Counter32
_CvIfCountOutRtpResponseMessages_Object = MibTableColumn
cvIfCountOutRtpResponseMessages = _CvIfCountOutRtpResponseMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 25),
    _CvIfCountOutRtpResponseMessages_Type()
)
cvIfCountOutRtpResponseMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutRtpResponseMessages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutRtpResponseMessages.setDescription("VINES protocol count of output RTP Response messages.")
_CvIfCountOutRtpRedirectMessages_Type = Counter32
_CvIfCountOutRtpRedirectMessages_Object = MibTableColumn
cvIfCountOutRtpRedirectMessages = _CvIfCountOutRtpRedirectMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 26),
    _CvIfCountOutRtpRedirectMessages_Type()
)
cvIfCountOutRtpRedirectMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutRtpRedirectMessages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutRtpRedirectMessages.setDescription("VINES protocol count of output RTP Redirect messages.")
_CvIfCountOutSppMessages_Type = Counter32
_CvIfCountOutSppMessages_Object = MibTableColumn
cvIfCountOutSppMessages = _CvIfCountOutSppMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 27),
    _CvIfCountOutSppMessages_Type()
)
cvIfCountOutSppMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutSppMessages.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutSppMessages.setDescription("VINES protocol count of output SPP messages.")
_CvIfCountOutEchoPackets_Type = Counter32
_CvIfCountOutEchoPackets_Object = MibTableColumn
cvIfCountOutEchoPackets = _CvIfCountOutEchoPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 28),
    _CvIfCountOutEchoPackets_Type()
)
cvIfCountOutEchoPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutEchoPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutEchoPackets.setDescription("VINES protocol count of output IPC echo messages.")
_CvIfCountOutMacEchoPackets_Type = Counter32
_CvIfCountOutMacEchoPackets_Object = MibTableColumn
cvIfCountOutMacEchoPackets = _CvIfCountOutMacEchoPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 29),
    _CvIfCountOutMacEchoPackets_Type()
)
cvIfCountOutMacEchoPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutMacEchoPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutMacEchoPackets.setDescription("VINES protocol count of output IPCMAC layer echo frames.")
_CvIfCountOutProxyPackets_Type = Counter32
_CvIfCountOutProxyPackets_Object = MibTableColumn
cvIfCountOutProxyPackets = _CvIfCountOutProxyPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 1, 4, 3, 1, 30),
    _CvIfCountOutProxyPackets_Type()
)
cvIfCountOutProxyPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvIfCountOutProxyPackets.setStatus("current")
if mibBuilder.loadTexts:
    cvIfCountOutProxyPackets.setDescription("VINES protocol count of proxy packets sent.")
_CiscoVinesMIBConformance_ObjectIdentity = ObjectIdentity
ciscoVinesMIBConformance = _CiscoVinesMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 3)
)
_CiscoVinesMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoVinesMIBCompliances = _CiscoVinesMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 3, 1)
)
_CiscoVinesMIBGroups_ObjectIdentity = ObjectIdentity
ciscoVinesMIBGroups = _CiscoVinesMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 3, 2)
)

# Managed Objects groups

ciscoVinesMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 3, 2, 1)
)
ciscoVinesMIBGroup.setObjects(
      *(("CISCO-VINES-MIB", "cvBasicNetwork"),
        ("CISCO-VINES-MIB", "cvBasicHost"),
        ("CISCO-VINES-MIB", "cvBasicNextClient"),
        ("CISCO-VINES-MIB", "cvForwNeighborNeighborCount"),
        ("CISCO-VINES-MIB", "cvForwNeighborPathCount"),
        ("CISCO-VINES-MIB", "cvForwNeighborVersion"),
        ("CISCO-VINES-MIB", "cvForwNeighborSource"),
        ("CISCO-VINES-MIB", "cvForwNeighborRtpVersion"),
        ("CISCO-VINES-MIB", "cvForwNeighborUsageType"),
        ("CISCO-VINES-MIB", "cvForwNeighborAge"),
        ("CISCO-VINES-MIB", "cvForwNeighborMetric"),
        ("CISCO-VINES-MIB", "cvForwNeighborUses"),
        ("CISCO-VINES-MIB", "cvForwRouteRouterCount"),
        ("CISCO-VINES-MIB", "cvForwRouteRouteCount"),
        ("CISCO-VINES-MIB", "cvForwRouteVersion"),
        ("CISCO-VINES-MIB", "cvForwRouteUpdateCountdown"),
        ("CISCO-VINES-MIB", "cvForwRouteSource"),
        ("CISCO-VINES-MIB", "cvForwRouteRtpVersion"),
        ("CISCO-VINES-MIB", "cvForwRouteUseNext"),
        ("CISCO-VINES-MIB", "cvForwRouteForwardBroadcast"),
        ("CISCO-VINES-MIB", "cvForwRouteSuppress"),
        ("CISCO-VINES-MIB", "cvForwRouteLoadShareEligible"),
        ("CISCO-VINES-MIB", "cvForwRouteAge"),
        ("CISCO-VINES-MIB", "cvForwRouteMetric"),
        ("CISCO-VINES-MIB", "cvForwRouteUses"),
        ("CISCO-VINES-MIB", "cvTotalInputPackets"),
        ("CISCO-VINES-MIB", "cvTotalOutputPackets"),
        ("CISCO-VINES-MIB", "cvTotalLocalDestPackets"),
        ("CISCO-VINES-MIB", "cvTotalForwardedPackets"),
        ("CISCO-VINES-MIB", "cvTotalBroadcastInPackets"),
        ("CISCO-VINES-MIB", "cvTotalBroadcastOutPackets"),
        ("CISCO-VINES-MIB", "cvTotalBroadcastForwardPackets"),
        ("CISCO-VINES-MIB", "cvTotalLanOnlyPackets"),
        ("CISCO-VINES-MIB", "cvTotalNotOver4800Packets"),
        ("CISCO-VINES-MIB", "cvTotalNoChargesPackets"),
        ("CISCO-VINES-MIB", "cvTotalFormatErrors"),
        ("CISCO-VINES-MIB", "cvTotalChecksumErrors"),
        ("CISCO-VINES-MIB", "cvTotalHopCountsExceeded"),
        ("CISCO-VINES-MIB", "cvTotalNoRouteDrops"),
        ("CISCO-VINES-MIB", "cvTotalEncapsFailedDrops"),
        ("CISCO-VINES-MIB", "cvTotalUnknownPackets"),
        ("CISCO-VINES-MIB", "cvTotalIcpInPackets"),
        ("CISCO-VINES-MIB", "cvTotalIcpOutPackets"),
        ("CISCO-VINES-MIB", "cvTotalMetricOutPackets"),
        ("CISCO-VINES-MIB", "cvTotalMacEchoInPackets"),
        ("CISCO-VINES-MIB", "cvTotalMacEchoOutPackets"),
        ("CISCO-VINES-MIB", "cvTotalEchoInPackets"),
        ("CISCO-VINES-MIB", "cvTotalEchoOutPackets"),
        ("CISCO-VINES-MIB", "cvTotalProxyOutPackets"),
        ("CISCO-VINES-MIB", "cvTotalProxyReplyOutPackets"),
        ("CISCO-VINES-MIB", "cvIfConfigMetric"),
        ("CISCO-VINES-MIB", "cvIfConfigEncapsulation"),
        ("CISCO-VINES-MIB", "cvIfConfigAccesslist"),
        ("CISCO-VINES-MIB", "cvIfConfigPropagate"),
        ("CISCO-VINES-MIB", "cvIfConfigArpEnabled"),
        ("CISCO-VINES-MIB", "cvIfConfigServerless"),
        ("CISCO-VINES-MIB", "cvIfConfigRedirectInterval"),
        ("CISCO-VINES-MIB", "cvIfConfigSplitDisabled"),
        ("CISCO-VINES-MIB", "cvIfConfigLineup"),
        ("CISCO-VINES-MIB", "cvIfConfigFastokay"),
        ("CISCO-VINES-MIB", "cvIfConfigRouteCache"),
        ("CISCO-VINES-MIB", "cvIfConfigInputRouterFilter"),
        ("CISCO-VINES-MIB", "cvIfConfigInputNetworkFilter"),
        ("CISCO-VINES-MIB", "cvIfConfigOutputNetworkFilter"),
        ("CISCO-VINES-MIB", "cvIfCountInNotEnabledDrops"),
        ("CISCO-VINES-MIB", "cvIfCountInFormatErrors"),
        ("CISCO-VINES-MIB", "cvIfCountInLocalDestPackets"),
        ("CISCO-VINES-MIB", "cvIfCountInBroadcastPackets"),
        ("CISCO-VINES-MIB", "cvIfCountInForwardedPackets"),
        ("CISCO-VINES-MIB", "cvIfCountInNoRouteDrops"),
        ("CISCO-VINES-MIB", "cvIfCountInZeroHopCountDrops"),
        ("CISCO-VINES-MIB", "cvIfCountInChecksumErrors"),
        ("CISCO-VINES-MIB", "cvIfCountInArpQueryRequests"),
        ("CISCO-VINES-MIB", "cvIfCountInArpQueryResponses"),
        ("CISCO-VINES-MIB", "cvIfCountInArpAssignmentRequests"),
        ("CISCO-VINES-MIB", "cvIfCountInArpAssignmentResponses"),
        ("CISCO-VINES-MIB", "cvIfCountInArpIllegalMessages"),
        ("CISCO-VINES-MIB", "cvIfCountInIcpErrorMessages"),
        ("CISCO-VINES-MIB", "cvIfCountInIcpMetricMessages"),
        ("CISCO-VINES-MIB", "cvIfCountInIcpIllegalMessages"),
        ("CISCO-VINES-MIB", "cvIfCountInIpcMessages"),
        ("CISCO-VINES-MIB", "cvIfCountInRtp0Messages"),
        ("CISCO-VINES-MIB", "cvIfCountInRtp1Messages"),
        ("CISCO-VINES-MIB", "cvIfCountInRtp2Messages"),
        ("CISCO-VINES-MIB", "cvIfCountInRtp3Messages"),
        ("CISCO-VINES-MIB", "cvIfCountInRtpUpdateMessages"),
        ("CISCO-VINES-MIB", "cvIfCountInRtpResponseMessages"),
        ("CISCO-VINES-MIB", "cvIfCountInRtpRedirectMessages"),
        ("CISCO-VINES-MIB", "cvIfCountInRtpIllegalMessages"),
        ("CISCO-VINES-MIB", "cvIfCountInSppMessages"),
        ("CISCO-VINES-MIB", "cvIfCountInIpUnknownProtocols"),
        ("CISCO-VINES-MIB", "cvIfCountInIpcUnknownPorts"),
        ("CISCO-VINES-MIB", "cvIfCountInBroadcastsHelpered"),
        ("CISCO-VINES-MIB", "cvIfCountInBroadcastsForwarded"),
        ("CISCO-VINES-MIB", "cvIfCountInBroadcastDuplicates"),
        ("CISCO-VINES-MIB", "cvIfCountInEchoPackets"),
        ("CISCO-VINES-MIB", "cvIfCountInMacEchoPackets"),
        ("CISCO-VINES-MIB", "cvIfCountInProxyReplyPackets"),
        ("CISCO-VINES-MIB", "cvIfCountOutUnicastPackets"),
        ("CISCO-VINES-MIB", "cvIfCountOutBroadcastPackets"),
        ("CISCO-VINES-MIB", "cvIfCountOutForwardedPackets"),
        ("CISCO-VINES-MIB", "cvIfCountOutEncapsulationFailures"),
        ("CISCO-VINES-MIB", "cvIfCountOutAccessFailures"),
        ("CISCO-VINES-MIB", "cvIfCountOutDownFailures"),
        ("CISCO-VINES-MIB", "cvIfCountOutPacketsNotBroadcastToSource"),
        ("CISCO-VINES-MIB", "cvIfCountOutPacketsNotBroadcastLanOnly"),
        ("CISCO-VINES-MIB", "cvIfCountOutPacketsNotBroadcastNotOver4800"),
        ("CISCO-VINES-MIB", "cvIfCountOutPacketsNotBroadcastNoCharge"),
        ("CISCO-VINES-MIB", "cvIfCountOutBroadcastsForwarded"),
        ("CISCO-VINES-MIB", "cvIfCountOutBroadcastsHelpered"),
        ("CISCO-VINES-MIB", "cvIfCountOutArpQueryRequests"),
        ("CISCO-VINES-MIB", "cvIfCountOutArpQueryResponses"),
        ("CISCO-VINES-MIB", "cvIfCountOutArpAssignmentRequests"),
        ("CISCO-VINES-MIB", "cvIfCountOutArpAssignmentResponses"),
        ("CISCO-VINES-MIB", "cvIfCountOutIcpErrorMessages"),
        ("CISCO-VINES-MIB", "cvIfCountOutIcpMetricMessages"),
        ("CISCO-VINES-MIB", "cvIfCountOutIpcMessages"),
        ("CISCO-VINES-MIB", "cvIfCountOutRtp0Messages"),
        ("CISCO-VINES-MIB", "cvIfCountOutRtpRequestMessages"),
        ("CISCO-VINES-MIB", "cvIfCountOutRtp2Messages"),
        ("CISCO-VINES-MIB", "cvIfCountOutRtp3Messages"),
        ("CISCO-VINES-MIB", "cvIfCountOutRtpUpdateMessages"),
        ("CISCO-VINES-MIB", "cvIfCountOutRtpResponseMessages"),
        ("CISCO-VINES-MIB", "cvIfCountOutRtpRedirectMessages"),
        ("CISCO-VINES-MIB", "cvIfCountOutSppMessages"),
        ("CISCO-VINES-MIB", "cvIfCountOutEchoPackets"),
        ("CISCO-VINES-MIB", "cvIfCountOutMacEchoPackets"),
        ("CISCO-VINES-MIB", "cvIfCountOutProxyPackets"))
)
if mibBuilder.loadTexts:
    ciscoVinesMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVinesMIBGroup.setDescription("A collection of objects providing VINES monitoring.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoVinesMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 17, 3, 1, 1)
)
ciscoVinesMIBCompliance.setObjects(
    ("CISCO-VINES-MIB", "ciscoVinesMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoVinesMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVinesMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco VINES MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VINES-MIB",
    **{"VinesNetworkNumber": VinesNetworkNumber,
       "VinesHostNumber": VinesHostNumber,
       "VinesMetric": VinesMetric,
       "ciscoVinesMIB": ciscoVinesMIB,
       "ciscoVinesMIBObjects": ciscoVinesMIBObjects,
       "cvBasic": cvBasic,
       "cvBasicNetwork": cvBasicNetwork,
       "cvBasicHost": cvBasicHost,
       "cvBasicNextClient": cvBasicNextClient,
       "cvForwarding": cvForwarding,
       "cvForwNeighborNeighborCount": cvForwNeighborNeighborCount,
       "cvForwNeighborPathCount": cvForwNeighborPathCount,
       "cvForwNeighborVersion": cvForwNeighborVersion,
       "cvForwNeighborTable": cvForwNeighborTable,
       "cvForwNeighborEntry": cvForwNeighborEntry,
       "cvForwNeighborNetwork": cvForwNeighborNetwork,
       "cvForwNeighborHost": cvForwNeighborHost,
       "cvForwNeighborPhysAddress": cvForwNeighborPhysAddress,
       "cvForwNeighborSource": cvForwNeighborSource,
       "cvForwNeighborRtpVersion": cvForwNeighborRtpVersion,
       "cvForwNeighborUsageType": cvForwNeighborUsageType,
       "cvForwNeighborAge": cvForwNeighborAge,
       "cvForwNeighborMetric": cvForwNeighborMetric,
       "cvForwNeighborUses": cvForwNeighborUses,
       "cvForwRouteRouterCount": cvForwRouteRouterCount,
       "cvForwRouteRouteCount": cvForwRouteRouteCount,
       "cvForwRouteVersion": cvForwRouteVersion,
       "cvForwRouteUpdateCountdown": cvForwRouteUpdateCountdown,
       "cvForwRouteTable": cvForwRouteTable,
       "cvForwRouteEntry": cvForwRouteEntry,
       "cvForwRouteNetworkNumber": cvForwRouteNetworkNumber,
       "cvForwRouteNeighborNetwork": cvForwRouteNeighborNetwork,
       "cvForwRouteSource": cvForwRouteSource,
       "cvForwRouteRtpVersion": cvForwRouteRtpVersion,
       "cvForwRouteUseNext": cvForwRouteUseNext,
       "cvForwRouteForwardBroadcast": cvForwRouteForwardBroadcast,
       "cvForwRouteSuppress": cvForwRouteSuppress,
       "cvForwRouteLoadShareEligible": cvForwRouteLoadShareEligible,
       "cvForwRouteAge": cvForwRouteAge,
       "cvForwRouteMetric": cvForwRouteMetric,
       "cvForwRouteUses": cvForwRouteUses,
       "cvTotal": cvTotal,
       "cvTotalInputPackets": cvTotalInputPackets,
       "cvTotalOutputPackets": cvTotalOutputPackets,
       "cvTotalLocalDestPackets": cvTotalLocalDestPackets,
       "cvTotalForwardedPackets": cvTotalForwardedPackets,
       "cvTotalBroadcastInPackets": cvTotalBroadcastInPackets,
       "cvTotalBroadcastOutPackets": cvTotalBroadcastOutPackets,
       "cvTotalBroadcastForwardPackets": cvTotalBroadcastForwardPackets,
       "cvTotalLanOnlyPackets": cvTotalLanOnlyPackets,
       "cvTotalNotOver4800Packets": cvTotalNotOver4800Packets,
       "cvTotalNoChargesPackets": cvTotalNoChargesPackets,
       "cvTotalFormatErrors": cvTotalFormatErrors,
       "cvTotalChecksumErrors": cvTotalChecksumErrors,
       "cvTotalHopCountsExceeded": cvTotalHopCountsExceeded,
       "cvTotalNoRouteDrops": cvTotalNoRouteDrops,
       "cvTotalEncapsFailedDrops": cvTotalEncapsFailedDrops,
       "cvTotalUnknownPackets": cvTotalUnknownPackets,
       "cvTotalIcpInPackets": cvTotalIcpInPackets,
       "cvTotalIcpOutPackets": cvTotalIcpOutPackets,
       "cvTotalMetricOutPackets": cvTotalMetricOutPackets,
       "cvTotalMacEchoInPackets": cvTotalMacEchoInPackets,
       "cvTotalMacEchoOutPackets": cvTotalMacEchoOutPackets,
       "cvTotalEchoInPackets": cvTotalEchoInPackets,
       "cvTotalEchoOutPackets": cvTotalEchoOutPackets,
       "cvTotalProxyOutPackets": cvTotalProxyOutPackets,
       "cvTotalProxyReplyOutPackets": cvTotalProxyReplyOutPackets,
       "cvInterface": cvInterface,
       "cvIfConfigTable": cvIfConfigTable,
       "cvIfConfigEntry": cvIfConfigEntry,
       "cvIfConfigMetric": cvIfConfigMetric,
       "cvIfConfigEncapsulation": cvIfConfigEncapsulation,
       "cvIfConfigAccesslist": cvIfConfigAccesslist,
       "cvIfConfigPropagate": cvIfConfigPropagate,
       "cvIfConfigArpEnabled": cvIfConfigArpEnabled,
       "cvIfConfigServerless": cvIfConfigServerless,
       "cvIfConfigRedirectInterval": cvIfConfigRedirectInterval,
       "cvIfConfigSplitDisabled": cvIfConfigSplitDisabled,
       "cvIfConfigLineup": cvIfConfigLineup,
       "cvIfConfigFastokay": cvIfConfigFastokay,
       "cvIfConfigRouteCache": cvIfConfigRouteCache,
       "cvIfConfigInputRouterFilter": cvIfConfigInputRouterFilter,
       "cvIfConfigInputNetworkFilter": cvIfConfigInputNetworkFilter,
       "cvIfConfigOutputNetworkFilter": cvIfConfigOutputNetworkFilter,
       "cvIfCountInTable": cvIfCountInTable,
       "cvIfCountInEntry": cvIfCountInEntry,
       "cvIfCountInNotEnabledDrops": cvIfCountInNotEnabledDrops,
       "cvIfCountInFormatErrors": cvIfCountInFormatErrors,
       "cvIfCountInLocalDestPackets": cvIfCountInLocalDestPackets,
       "cvIfCountInBroadcastPackets": cvIfCountInBroadcastPackets,
       "cvIfCountInForwardedPackets": cvIfCountInForwardedPackets,
       "cvIfCountInNoRouteDrops": cvIfCountInNoRouteDrops,
       "cvIfCountInZeroHopCountDrops": cvIfCountInZeroHopCountDrops,
       "cvIfCountInChecksumErrors": cvIfCountInChecksumErrors,
       "cvIfCountInArpQueryRequests": cvIfCountInArpQueryRequests,
       "cvIfCountInArpQueryResponses": cvIfCountInArpQueryResponses,
       "cvIfCountInArpAssignmentRequests": cvIfCountInArpAssignmentRequests,
       "cvIfCountInArpAssignmentResponses": cvIfCountInArpAssignmentResponses,
       "cvIfCountInArpIllegalMessages": cvIfCountInArpIllegalMessages,
       "cvIfCountInIcpErrorMessages": cvIfCountInIcpErrorMessages,
       "cvIfCountInIcpMetricMessages": cvIfCountInIcpMetricMessages,
       "cvIfCountInIcpIllegalMessages": cvIfCountInIcpIllegalMessages,
       "cvIfCountInIpcMessages": cvIfCountInIpcMessages,
       "cvIfCountInRtp0Messages": cvIfCountInRtp0Messages,
       "cvIfCountInRtp1Messages": cvIfCountInRtp1Messages,
       "cvIfCountInRtp2Messages": cvIfCountInRtp2Messages,
       "cvIfCountInRtp3Messages": cvIfCountInRtp3Messages,
       "cvIfCountInRtpUpdateMessages": cvIfCountInRtpUpdateMessages,
       "cvIfCountInRtpResponseMessages": cvIfCountInRtpResponseMessages,
       "cvIfCountInRtpRedirectMessages": cvIfCountInRtpRedirectMessages,
       "cvIfCountInRtpIllegalMessages": cvIfCountInRtpIllegalMessages,
       "cvIfCountInSppMessages": cvIfCountInSppMessages,
       "cvIfCountInIpUnknownProtocols": cvIfCountInIpUnknownProtocols,
       "cvIfCountInIpcUnknownPorts": cvIfCountInIpcUnknownPorts,
       "cvIfCountInBroadcastsHelpered": cvIfCountInBroadcastsHelpered,
       "cvIfCountInBroadcastsForwarded": cvIfCountInBroadcastsForwarded,
       "cvIfCountInBroadcastDuplicates": cvIfCountInBroadcastDuplicates,
       "cvIfCountInEchoPackets": cvIfCountInEchoPackets,
       "cvIfCountInMacEchoPackets": cvIfCountInMacEchoPackets,
       "cvIfCountInProxyReplyPackets": cvIfCountInProxyReplyPackets,
       "cvIfCountOutTable": cvIfCountOutTable,
       "cvIfCountOutEntry": cvIfCountOutEntry,
       "cvIfCountOutUnicastPackets": cvIfCountOutUnicastPackets,
       "cvIfCountOutBroadcastPackets": cvIfCountOutBroadcastPackets,
       "cvIfCountOutForwardedPackets": cvIfCountOutForwardedPackets,
       "cvIfCountOutEncapsulationFailures": cvIfCountOutEncapsulationFailures,
       "cvIfCountOutAccessFailures": cvIfCountOutAccessFailures,
       "cvIfCountOutDownFailures": cvIfCountOutDownFailures,
       "cvIfCountOutPacketsNotBroadcastToSource": cvIfCountOutPacketsNotBroadcastToSource,
       "cvIfCountOutPacketsNotBroadcastLanOnly": cvIfCountOutPacketsNotBroadcastLanOnly,
       "cvIfCountOutPacketsNotBroadcastNotOver4800": cvIfCountOutPacketsNotBroadcastNotOver4800,
       "cvIfCountOutPacketsNotBroadcastNoCharge": cvIfCountOutPacketsNotBroadcastNoCharge,
       "cvIfCountOutBroadcastsForwarded": cvIfCountOutBroadcastsForwarded,
       "cvIfCountOutBroadcastsHelpered": cvIfCountOutBroadcastsHelpered,
       "cvIfCountOutArpQueryRequests": cvIfCountOutArpQueryRequests,
       "cvIfCountOutArpQueryResponses": cvIfCountOutArpQueryResponses,
       "cvIfCountOutArpAssignmentRequests": cvIfCountOutArpAssignmentRequests,
       "cvIfCountOutArpAssignmentResponses": cvIfCountOutArpAssignmentResponses,
       "cvIfCountOutIcpErrorMessages": cvIfCountOutIcpErrorMessages,
       "cvIfCountOutIcpMetricMessages": cvIfCountOutIcpMetricMessages,
       "cvIfCountOutIpcMessages": cvIfCountOutIpcMessages,
       "cvIfCountOutRtp0Messages": cvIfCountOutRtp0Messages,
       "cvIfCountOutRtpRequestMessages": cvIfCountOutRtpRequestMessages,
       "cvIfCountOutRtp2Messages": cvIfCountOutRtp2Messages,
       "cvIfCountOutRtp3Messages": cvIfCountOutRtp3Messages,
       "cvIfCountOutRtpUpdateMessages": cvIfCountOutRtpUpdateMessages,
       "cvIfCountOutRtpResponseMessages": cvIfCountOutRtpResponseMessages,
       "cvIfCountOutRtpRedirectMessages": cvIfCountOutRtpRedirectMessages,
       "cvIfCountOutSppMessages": cvIfCountOutSppMessages,
       "cvIfCountOutEchoPackets": cvIfCountOutEchoPackets,
       "cvIfCountOutMacEchoPackets": cvIfCountOutMacEchoPackets,
       "cvIfCountOutProxyPackets": cvIfCountOutProxyPackets,
       "ciscoVinesMIBConformance": ciscoVinesMIBConformance,
       "ciscoVinesMIBCompliances": ciscoVinesMIBCompliances,
       "ciscoVinesMIBCompliance": ciscoVinesMIBCompliance,
       "ciscoVinesMIBGroups": ciscoVinesMIBGroups,
       "ciscoVinesMIBGroup": ciscoVinesMIBGroup}
)
