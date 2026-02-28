# SNMP MIB module (CISCO-CONTENT-DELIVERY-STREAMING-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CONTENT-DELIVERY-STREAMING-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:10:50 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoContentDeliveryStreamingMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 708)
)
if mibBuilder.loadTexts:
    ciscoContentDeliveryStreamingMIB.setRevisions(
        ("2009-09-30 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoContentDeliveryStreamingMIB.setLastUpdated("200909300000Z")
if mibBuilder.loadTexts:
    ciscoContentDeliveryStreamingMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoContentDeliveryStreamingMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 800 553-NETS E-mail: cs-cds@cisco.com")
if mibBuilder.loadTexts:
    ciscoContentDeliveryStreamingMIB.setDescription("This MIB instrumentation is for managing the Content Delivery and Streaming functionality on Cisco devices. Contents are ingested into content delivery network and then distributed to clients. There are two types of contents in content delivery network - live and VOD. VOD contents can be pre-positioned or dynamically cached into the content delivery network. Live stream is ingested and delivered to a large audience using one-to-many split. Streaming protocols are supported, by different streaming modules. These include HTTP, RTSP, Microsoft Media Server, RTMP and their varieties. ACRONYM: CDN Content Delivery Network FMS Flash Media Streaming HC High Capacity MS Movie Streamer RTMP Real Time Messaging Protocol VOD Video On Demand WMT Window Media Technology GLOSSARY: Dynamic cache Content is dynamically ingested into Content Delivery Network when the server does not find a client's requested content in its local hard disk storage. Origin Server The server on which all original copies of content reside. It locates outside the CDN. Pre-position The content is ingested into Content Delivery Network at or near the point of planned use to reduce reaction time, and to ensure timely response to requests during initial phase of an operation. Real Time Messaging Protocol A multimedia streaming and RPC protocol primarily used in Adobe Flash. Upstream Server Upstream server is a server that is located higher in the Content Delivery Network hierarchy.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoCdsBandwidthUnitType(TextualConvention, Integer32):
    status = "current"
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
        *(("bytesPerSec", 1),
          ("kiloBytesPerSec", 2),
          ("megaBytesPerSec", 3),
          ("gigaBytesPerSec", 4))
    )

    if mibBuilder.loadTexts:
        description = "The unit of measurement for the bandwidth rate: bytesPerSec - number of bytes per second kiloBytesPerSec - number of kilobytes per second megaBytesPerSec - number of megabytes per second gigaBytesPerSec - number of gigabytes per second"


# MIB Managed Objects in the order of their OIDs

_CiscoCdsMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCdsMIBObjects = _CiscoCdsMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1)
)
_CcdsStreamingModule_ObjectIdentity = ObjectIdentity
ccdsStreamingModule = _CcdsStreamingModule_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1)
)
_CcdsStreamingStatsTable_Object = MibTable
ccdsStreamingStatsTable = _CcdsStreamingStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ccdsStreamingStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsTable.setDescription("This table contains the general statistics information for all streaming modules in content delivery environment.")
_CcdsStreamingStatsEntry_Object = MibTableRow
ccdsStreamingStatsEntry = _CcdsStreamingStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1)
)
ccdsStreamingStatsEntry.setIndexNames(
    (0, "CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsIndex"),
)
if mibBuilder.loadTexts:
    ccdsStreamingStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsEntry.setDescription("An entry (conceptual row) in the 'ccdsStreamingStatsTable'. Each row provides statistics for one streaming module or one live program. The ccdsStreamingStatsIndex identifies this entry. The ccdsStreamingStatsType indicates the entry type. If an entry represents a streaming module, it is created when the streaming module is enabled and delelted when the streaming module is disabled. If an entry represents a live program, it is created when the live program is added and deleted when the live program is removed.")


class _CcdsStreamingStatsIndex_Type(Unsigned32):
    """Custom type ccdsStreamingStatsIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CcdsStreamingStatsIndex_Type.__name__ = "Unsigned32"
_CcdsStreamingStatsIndex_Object = MibTableColumn
ccdsStreamingStatsIndex = _CcdsStreamingStatsIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1, 1),
    _CcdsStreamingStatsIndex_Type()
)
ccdsStreamingStatsIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccdsStreamingStatsIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsIndex.setDescription("An arbitrary index number to represent a statistics entry for a given type of streaming module instance or a live program. The type of this entry is identified by the value of the corresponding instance of 'ccdsStreamingStatsType'. The agent creates a row in this table when the streaming module is enabled and destroys it when the streaming module is disabled. The instance identifier value usage/re-usage and its management is implementation specific.")
_CcdsStreamingStatsDescr_Type = SnmpAdminString
_CcdsStreamingStatsDescr_Object = MibTableColumn
ccdsStreamingStatsDescr = _CcdsStreamingStatsDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1, 2),
    _CcdsStreamingStatsDescr_Type()
)
ccdsStreamingStatsDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdsStreamingStatsDescr.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsDescr.setDescription("This object indicates a human-readable string representing this streaming module instance or live program.")


class _CcdsStreamingStatsModuleType_Type(Integer32):
    """Custom type ccdsStreamingStatsModuleType based on Integer32"""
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
        *(("unknown", 1),
          ("http", 2),
          ("wmt", 3),
          ("ms", 4),
          ("fms", 5))
    )


_CcdsStreamingStatsModuleType_Type.__name__ = "Integer32"
_CcdsStreamingStatsModuleType_Object = MibTableColumn
ccdsStreamingStatsModuleType = _CcdsStreamingStatsModuleType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1, 3),
    _CcdsStreamingStatsModuleType_Type()
)
ccdsStreamingStatsModuleType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdsStreamingStatsModuleType.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsModuleType.setDescription("This object indicates the type of this statistic table entry. 'unknown' - If the module type is unknown, it is a module not yet defined at MIB design time. This is for extension purpose. 'http' - This is a http module. 'wmt' - This is a windows media technology module. 'ms' - This is a movie streamer module. 'fms' - This is a flash media streaming module.")
_CcdsStreamingStatsRequests_Type = Counter32
_CcdsStreamingStatsRequests_Object = MibTableColumn
ccdsStreamingStatsRequests = _CcdsStreamingStatsRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1, 4),
    _CcdsStreamingStatsRequests_Type()
)
ccdsStreamingStatsRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdsStreamingStatsRequests.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsRequests.setDescription("This object indicates the total number of end-user requests this streaming instance has received. The value of this object is sum total of the value of corresponding instance of 'ccdsStreamingStatsLiveRequests' and 'ccdsStreamingStatsVODRequests'.")
_CcdsStreamingStatsLiveRequests_Type = Counter32
_CcdsStreamingStatsLiveRequests_Object = MibTableColumn
ccdsStreamingStatsLiveRequests = _CcdsStreamingStatsLiveRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1, 5),
    _CcdsStreamingStatsLiveRequests_Type()
)
ccdsStreamingStatsLiveRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdsStreamingStatsLiveRequests.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsLiveRequests.setDescription("This object indicates the total number of end-user requests for live streams.")
_CcdsStreamingStatsVODRequests_Type = Counter32
_CcdsStreamingStatsVODRequests_Object = MibTableColumn
ccdsStreamingStatsVODRequests = _CcdsStreamingStatsVODRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1, 6),
    _CcdsStreamingStatsVODRequests_Type()
)
ccdsStreamingStatsVODRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdsStreamingStatsVODRequests.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsVODRequests.setDescription("This object indicates the total number of end-user requests for Video On Demand contents.")
_CcdsStreamingStatsPrepHitRequests_Type = Counter32
_CcdsStreamingStatsPrepHitRequests_Object = MibTableColumn
ccdsStreamingStatsPrepHitRequests = _CcdsStreamingStatsPrepHitRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1, 7),
    _CcdsStreamingStatsPrepHitRequests_Type()
)
ccdsStreamingStatsPrepHitRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdsStreamingStatsPrepHitRequests.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsPrepHitRequests.setDescription("This object indicates the total number of end-user requests for which requested contents are pre-positioned into local cache beforehand. These requests are served from local cache.")
_CcdsStreamingStatsCacheHitRequests_Type = Counter32
_CcdsStreamingStatsCacheHitRequests_Object = MibTableColumn
ccdsStreamingStatsCacheHitRequests = _CcdsStreamingStatsCacheHitRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1, 8),
    _CcdsStreamingStatsCacheHitRequests_Type()
)
ccdsStreamingStatsCacheHitRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdsStreamingStatsCacheHitRequests.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsCacheHitRequests.setDescription("This object indicates the total number of end-user requests which are served from previously cached contents.")
_CcdsStreamingStatsMissRequests_Type = Counter32
_CcdsStreamingStatsMissRequests_Object = MibTableColumn
ccdsStreamingStatsMissRequests = _CcdsStreamingStatsMissRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1, 9),
    _CcdsStreamingStatsMissRequests_Type()
)
ccdsStreamingStatsMissRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdsStreamingStatsMissRequests.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsMissRequests.setDescription("This object indicates the total number of end-user requests for which the requested contents are not available in local cache. These requests are either served by dynamically caching the content from origin server, or not served at all if the contents are not available on origin server.")
_CcdsStreamingStatsClientErrors_Type = Counter32
_CcdsStreamingStatsClientErrors_Object = MibTableColumn
ccdsStreamingStatsClientErrors = _CcdsStreamingStatsClientErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1, 10),
    _CcdsStreamingStatsClientErrors_Type()
)
ccdsStreamingStatsClientErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdsStreamingStatsClientErrors.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsClientErrors.setDescription("This object indicates the total number of failed end-user requests due to errors from the client-side.")
_CcdsStreamingStatsServerErrors_Type = Counter32
_CcdsStreamingStatsServerErrors_Object = MibTableColumn
ccdsStreamingStatsServerErrors = _CcdsStreamingStatsServerErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1, 11),
    _CcdsStreamingStatsServerErrors_Type()
)
ccdsStreamingStatsServerErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdsStreamingStatsServerErrors.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsServerErrors.setDescription("This object indicates the total number of failed end-user requests, due to errors encountered in either streaming module or upstream server, or the origin server.")
_CcdsStreamingStatsBlockedRequests_Type = Counter32
_CcdsStreamingStatsBlockedRequests_Object = MibTableColumn
ccdsStreamingStatsBlockedRequests = _CcdsStreamingStatsBlockedRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1, 12),
    _CcdsStreamingStatsBlockedRequests_Type()
)
ccdsStreamingStatsBlockedRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdsStreamingStatsBlockedRequests.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsBlockedRequests.setDescription("This object indicates the total number of end-user requests blocked by this streaming module instance. Requests are refused and error response are sent. The reason might be one of, but not limited to, URL filtering, Authentication failure, or rule template match, etc.")
_CcdsStreamingStatsServedBytes_Type = Counter32
_CcdsStreamingStatsServedBytes_Object = MibTableColumn
ccdsStreamingStatsServedBytes = _CcdsStreamingStatsServedBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1, 13),
    _CcdsStreamingStatsServedBytes_Type()
)
ccdsStreamingStatsServedBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdsStreamingStatsServedBytes.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsServedBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    ccdsStreamingStatsServedBytes.setDescription("This object indicates the total number of bytes in the response served by this streaming module instance. The value of this object is same as the value of the corresponding instance of 'ccdsStreamingStatsHCServedBytes' (64 bit version), differing only in the capacity.")
_CcdsStreamingStatsHCServedBytes_Type = Counter64
_CcdsStreamingStatsHCServedBytes_Object = MibTableColumn
ccdsStreamingStatsHCServedBytes = _CcdsStreamingStatsHCServedBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1, 14),
    _CcdsStreamingStatsHCServedBytes_Type()
)
ccdsStreamingStatsHCServedBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdsStreamingStatsHCServedBytes.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsHCServedBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    ccdsStreamingStatsHCServedBytes.setDescription("This object indicates the total number of bytes in the response served by this streaming module instance. The value of this object is same as the value of the corresponding instance of 'ccdsStreamingStatsServedBytes' (32 bit version), differing only in the capacity.")
_CcdsStreamingStatsLiveBytes_Type = Counter32
_CcdsStreamingStatsLiveBytes_Object = MibTableColumn
ccdsStreamingStatsLiveBytes = _CcdsStreamingStatsLiveBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1, 15),
    _CcdsStreamingStatsLiveBytes_Type()
)
ccdsStreamingStatsLiveBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdsStreamingStatsLiveBytes.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsLiveBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    ccdsStreamingStatsLiveBytes.setDescription("This object indicates total live stream bytes served by this streaming module instance. The value of this object is same as the value of the corresponding instance of 'ccdsStreamingStatsHCLiveBytes' (64 bit version), differing only in the capacity.")
_CcdsStreamingStatsHCLiveBytes_Type = Counter64
_CcdsStreamingStatsHCLiveBytes_Object = MibTableColumn
ccdsStreamingStatsHCLiveBytes = _CcdsStreamingStatsHCLiveBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1, 16),
    _CcdsStreamingStatsHCLiveBytes_Type()
)
ccdsStreamingStatsHCLiveBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdsStreamingStatsHCLiveBytes.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsHCLiveBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    ccdsStreamingStatsHCLiveBytes.setDescription("This object indicates total live stream bytes served by this streaming module instance. The value of this object is same as the value of the corresponding instance of 'ccdsStreamingStatsLiveBytes' (32 bit version), differing only in the capacity.")
_CcdsStreamingStatsVODBytes_Type = Counter32
_CcdsStreamingStatsVODBytes_Object = MibTableColumn
ccdsStreamingStatsVODBytes = _CcdsStreamingStatsVODBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1, 17),
    _CcdsStreamingStatsVODBytes_Type()
)
ccdsStreamingStatsVODBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdsStreamingStatsVODBytes.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsVODBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    ccdsStreamingStatsVODBytes.setDescription("This object indicates total bytes served for VOD requests, which are read from local cache, by this streaming module instance. The value of this object is same as the value of the corresponding instance of 'ccdsStreamingStatsHCVODBytes' (64 bit version), differing only in the capacity.")
_CcdsStreamingStatsHCVODBytes_Type = Counter64
_CcdsStreamingStatsHCVODBytes_Object = MibTableColumn
ccdsStreamingStatsHCVODBytes = _CcdsStreamingStatsHCVODBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1, 18),
    _CcdsStreamingStatsHCVODBytes_Type()
)
ccdsStreamingStatsHCVODBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdsStreamingStatsHCVODBytes.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsHCVODBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    ccdsStreamingStatsHCVODBytes.setDescription("This object indicates total bytes served for VOD requests, which are read from local cache, by this streaming module instance. The value of this object is same as the value of the corresponding instance of 'ccdsStreamingStatsVODBytes' (32 bit version), differing only in the capacity.")
_CcdsStreamingStatsBandwidthUnit_Type = CiscoCdsBandwidthUnitType
_CcdsStreamingStatsBandwidthUnit_Object = MibTableColumn
ccdsStreamingStatsBandwidthUnit = _CcdsStreamingStatsBandwidthUnit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1, 19),
    _CcdsStreamingStatsBandwidthUnit_Type()
)
ccdsStreamingStatsBandwidthUnit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdsStreamingStatsBandwidthUnit.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsBandwidthUnit.setDescription("This object indicates the type unit for the bandwidth rate in the value of the corresponding instance of 'ccdsStreamingStatsBandwidthRate'.")


class _CcdsStreamingStatsBandwidthRate_Type(Gauge32):
    """Custom type ccdsStreamingStatsBandwidthRate based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CcdsStreamingStatsBandwidthRate_Type.__name__ = "Gauge32"
_CcdsStreamingStatsBandwidthRate_Object = MibTableColumn
ccdsStreamingStatsBandwidthRate = _CcdsStreamingStatsBandwidthRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1, 20),
    _CcdsStreamingStatsBandwidthRate_Type()
)
ccdsStreamingStatsBandwidthRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdsStreamingStatsBandwidthRate.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsBandwidthRate.setDescription("This object indicates the current bandwidth rate occupied by this streaming module instance.")
_CcdsStreamingStatsConcurrentRequests_Type = Gauge32
_CcdsStreamingStatsConcurrentRequests_Object = MibTableColumn
ccdsStreamingStatsConcurrentRequests = _CcdsStreamingStatsConcurrentRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 1, 1, 1, 1, 21),
    _CcdsStreamingStatsConcurrentRequests_Type()
)
ccdsStreamingStatsConcurrentRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccdsStreamingStatsConcurrentRequests.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsConcurrentRequests.setDescription("This object indicates the number of concurrent requests this streaming module instance is serving at current time.")
_CiscoCdsMIBConformance_ObjectIdentity = ObjectIdentity
ciscoCdsMIBConformance = _CiscoCdsMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 2)
)
_CiscoCdsMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCdsMIBCompliances = _CiscoCdsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 2, 1)
)
_CiscoCdsMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCdsMIBGroups = _CiscoCdsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 2, 2)
)

# Managed Objects groups

ccdsStreamingStatsGeneralGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 2, 2, 1)
)
ccdsStreamingStatsGeneralGroup.setObjects(
      *(("CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsDescr"),
        ("CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsModuleType"),
        ("CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsRequests"),
        ("CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsClientErrors"),
        ("CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsServerErrors"),
        ("CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsBlockedRequests"),
        ("CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsPrepHitRequests"),
        ("CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsCacheHitRequests"),
        ("CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsMissRequests"),
        ("CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsLiveRequests"),
        ("CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsLiveBytes"),
        ("CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsHCLiveBytes"),
        ("CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsVODRequests"),
        ("CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsVODBytes"),
        ("CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsHCVODBytes"),
        ("CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsServedBytes"),
        ("CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsHCServedBytes"),
        ("CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsBandwidthUnit"),
        ("CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsBandwidthRate"),
        ("CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsConcurrentRequests"))
)
if mibBuilder.loadTexts:
    ccdsStreamingStatsGeneralGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccdsStreamingStatsGeneralGroup.setDescription("A collection of objects providing general statistics information of streaming module.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoCdsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 708, 2, 1, 1)
)
ciscoCdsMIBCompliance.setObjects(
    ("CISCO-CONTENT-DELIVERY-STREAMING-MIB", "ccdsStreamingStatsGeneralGroup")
)
if mibBuilder.loadTexts:
    ciscoCdsMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCdsMIBCompliance.setDescription("The compliance statement for Cisco Systems entities which implement CISCO-CONTENT-DELIVERY-STREAMING-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CONTENT-DELIVERY-STREAMING-MIB",
    **{"CiscoCdsBandwidthUnitType": CiscoCdsBandwidthUnitType,
       "ciscoContentDeliveryStreamingMIB": ciscoContentDeliveryStreamingMIB,
       "ciscoCdsMIBObjects": ciscoCdsMIBObjects,
       "ccdsStreamingModule": ccdsStreamingModule,
       "ccdsStreamingStatsTable": ccdsStreamingStatsTable,
       "ccdsStreamingStatsEntry": ccdsStreamingStatsEntry,
       "ccdsStreamingStatsIndex": ccdsStreamingStatsIndex,
       "ccdsStreamingStatsDescr": ccdsStreamingStatsDescr,
       "ccdsStreamingStatsModuleType": ccdsStreamingStatsModuleType,
       "ccdsStreamingStatsRequests": ccdsStreamingStatsRequests,
       "ccdsStreamingStatsLiveRequests": ccdsStreamingStatsLiveRequests,
       "ccdsStreamingStatsVODRequests": ccdsStreamingStatsVODRequests,
       "ccdsStreamingStatsPrepHitRequests": ccdsStreamingStatsPrepHitRequests,
       "ccdsStreamingStatsCacheHitRequests": ccdsStreamingStatsCacheHitRequests,
       "ccdsStreamingStatsMissRequests": ccdsStreamingStatsMissRequests,
       "ccdsStreamingStatsClientErrors": ccdsStreamingStatsClientErrors,
       "ccdsStreamingStatsServerErrors": ccdsStreamingStatsServerErrors,
       "ccdsStreamingStatsBlockedRequests": ccdsStreamingStatsBlockedRequests,
       "ccdsStreamingStatsServedBytes": ccdsStreamingStatsServedBytes,
       "ccdsStreamingStatsHCServedBytes": ccdsStreamingStatsHCServedBytes,
       "ccdsStreamingStatsLiveBytes": ccdsStreamingStatsLiveBytes,
       "ccdsStreamingStatsHCLiveBytes": ccdsStreamingStatsHCLiveBytes,
       "ccdsStreamingStatsVODBytes": ccdsStreamingStatsVODBytes,
       "ccdsStreamingStatsHCVODBytes": ccdsStreamingStatsHCVODBytes,
       "ccdsStreamingStatsBandwidthUnit": ccdsStreamingStatsBandwidthUnit,
       "ccdsStreamingStatsBandwidthRate": ccdsStreamingStatsBandwidthRate,
       "ccdsStreamingStatsConcurrentRequests": ccdsStreamingStatsConcurrentRequests,
       "ciscoCdsMIBConformance": ciscoCdsMIBConformance,
       "ciscoCdsMIBCompliances": ciscoCdsMIBCompliances,
       "ciscoCdsMIBCompliance": ciscoCdsMIBCompliance,
       "ciscoCdsMIBGroups": ciscoCdsMIBGroups,
       "ccdsStreamingStatsGeneralGroup": ccdsStreamingStatsGeneralGroup}
)
