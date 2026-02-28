# SNMP MIB module (CISCO-APPLICATION-ACCELERATION-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-APPLICATION-ACCELERATION-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:37 2026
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

(InetPortNumber,) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetPortNumber")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoApplicationAccelerationMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 594)
)
if mibBuilder.loadTexts:
    ciscoApplicationAccelerationMIB.setRevisions(
        ("2006-10-30 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoApplicationAccelerationMIB.setLastUpdated("200610300000Z")
if mibBuilder.loadTexts:
    ciscoApplicationAccelerationMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoApplicationAccelerationMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-avs@cisco.com")
if mibBuilder.loadTexts:
    ciscoApplicationAccelerationMIB.setDescription("This is a MIB for managing Application Acceleration System(s). This MIB includes instrumentation for providing the performance statistics and status of the condenser which is the core of the Application Acceleration System. A condenser is a software accelerator that applies several optimization techniques to accelerate Web application access. The condenser application accelerates and optimizes any HTML or XML-based application over HTTP resulting in response time improvements and decrease in bandwidth requirements. This application shall reside in a content switching module or appliance. Acronyms and terminology: HTTP In this MIB it refers to both secure ('HTTPS') as well as non-secure ('HTTP') web traffic. IMS If-Modified-Since is an HTTP request type. The If-Modified-Since request-header field is used with a method to make it conditional: if the requested variant has not been modified since the time specified in this field, an entity will not be returned from the server; instead, a '304' ('not modified') response will be returned without any message-body. Delta It is the ability of condenser to dynamically update client browser caches directly with content differences, or deltas, resulting in faster page downloads. FlashForward FlashForward is a object acceleration technology that eliminates network delays associated with embedded cacheable web objects such as images, style sheets, JavaScript files, etc. FlashForward object acceleration places the responsibility for validating object freshness on the condenser, rather than on the client, making it more efficient. With FlashForward, the client never needs to validate the freshness of browser-cached objects with the origin server, thus significantly accelerating page downloads, and reducing both upstream and downstream traffic associated with object validation requests. Transformation It is the change applied on the incoming web traffic, as part of specific optimization method like delta or flashforward, to achieve web traffic acceleration. Objects All the non-textual embedded components of a web page are referred to as Objects in this MIB. Condensable It refers to all objects that can be subjected to optimization by condenser. Non-Condensable It refers to all objects that cannot be subjected to optimization by condenser. REFERENCE [1] Hypertext Transfer Protocol -- HTTP/1.1, RFC 2616 Section 14.25 If-Modified-Since. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CaaState(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("impaired", 2),
          ("down", 3))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention provides the current state of the condenser. The semantics are as follows. 'active' : condenser is running and serving HTTP requests. 'impaired' : condenser is running, but not serving any HTTP requests. 'down' : condenser is not running."


# MIB Managed Objects in the order of their OIDs

_CaaMIBNotifications_ObjectIdentity = ObjectIdentity
caaMIBNotifications = _CaaMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 0)
)
_CaaMIBObjects_ObjectIdentity = ObjectIdentity
caaMIBObjects = _CaaMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1)
)
_CaaStats_ObjectIdentity = ObjectIdentity
caaStats = _CaaStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1)
)
_CaaStatTable_Object = MibTable
caaStatTable = _CaaStatTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1)
)
if mibBuilder.loadTexts:
    caaStatTable.setStatus("current")
if mibBuilder.loadTexts:
    caaStatTable.setDescription("This table provides the information about the performance related statistics and the status of the condenser on this system. An entry is added to this system automatically by the agent when the system boots up. ")
_CaaStatEntry_Object = MibTableRow
caaStatEntry = _CaaStatEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1)
)
caaStatEntry.setIndexNames(
    (0, "CISCO-APPLICATION-ACCELERATION-MIB", "caaPort"),
)
if mibBuilder.loadTexts:
    caaStatEntry.setStatus("current")
if mibBuilder.loadTexts:
    caaStatEntry.setDescription("An entry in caaStatTable and corresponds to the performance statistics and status of a condenser on the system.")


class _CaaPort_Type(InetPortNumber):
    """Custom type caaPort based on InetPortNumber"""
    subtypeSpec = InetPortNumber.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CaaPort_Type.__name__ = "InetPortNumber"
_CaaPort_Object = MibTableColumn
caaPort = _CaaPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1, 1),
    _CaaPort_Type()
)
caaPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caaPort.setStatus("current")
if mibBuilder.loadTexts:
    caaPort.setDescription("This object represents the port on which the condenser listens.")
_CaaState_Type = CaaState
_CaaState_Object = MibTableColumn
caaState = _CaaState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1, 2),
    _CaaState_Type()
)
caaState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caaState.setStatus("current")
if mibBuilder.loadTexts:
    caaState.setDescription("This object represents the current state of the condenser.")
_CaaRequests_Type = Counter32
_CaaRequests_Object = MibTableColumn
caaRequests = _CaaRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1, 3),
    _CaaRequests_Type()
)
caaRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caaRequests.setStatus("current")
if mibBuilder.loadTexts:
    caaRequests.setUnits("requests")
if mibBuilder.loadTexts:
    caaRequests.setDescription("This object represents the total number of end-user HTTP requests the condenser has received.")
_CaaNoncondensableRequests_Type = Counter32
_CaaNoncondensableRequests_Object = MibTableColumn
caaNoncondensableRequests = _CaaNoncondensableRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1, 4),
    _CaaNoncondensableRequests_Type()
)
caaNoncondensableRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caaNoncondensableRequests.setStatus("current")
if mibBuilder.loadTexts:
    caaNoncondensableRequests.setUnits("requests")
if mibBuilder.loadTexts:
    caaNoncondensableRequests.setDescription("This object represents the total number of end-user HTTP requests the condenser has received, that cannot be optimized.")
_CaaRequestedObjectSize_Type = Counter32
_CaaRequestedObjectSize_Object = MibTableColumn
caaRequestedObjectSize = _CaaRequestedObjectSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1, 5),
    _CaaRequestedObjectSize_Type()
)
caaRequestedObjectSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caaRequestedObjectSize.setStatus("current")
if mibBuilder.loadTexts:
    caaRequestedObjectSize.setUnits("bytes")
if mibBuilder.loadTexts:
    caaRequestedObjectSize.setDescription("This object represents the accumulated size (in bytes) of each end-user requested object.")
_CaaFinalResponseSize_Type = Counter32
_CaaFinalResponseSize_Object = MibTableColumn
caaFinalResponseSize = _CaaFinalResponseSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1, 6),
    _CaaFinalResponseSize_Type()
)
caaFinalResponseSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caaFinalResponseSize.setStatus("current")
if mibBuilder.loadTexts:
    caaFinalResponseSize.setUnits("bytes")
if mibBuilder.loadTexts:
    caaFinalResponseSize.setDescription("This object represents the accumulated size (in bytes) of each responses, both for condensable and non-condensable end-user HTTP request.")
_CaaLastRestartedTime_Type = DateAndTime
_CaaLastRestartedTime_Object = MibTableColumn
caaLastRestartedTime = _CaaLastRestartedTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1, 7),
    _CaaLastRestartedTime_Type()
)
caaLastRestartedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caaLastRestartedTime.setStatus("current")
if mibBuilder.loadTexts:
    caaLastRestartedTime.setDescription("This object represents the time when the condenser was last started.")
_CaaTransformed_Type = Counter32
_CaaTransformed_Object = MibTableColumn
caaTransformed = _CaaTransformed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1, 8),
    _CaaTransformed_Type()
)
caaTransformed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caaTransformed.setStatus("current")
if mibBuilder.loadTexts:
    caaTransformed.setUnits("transformations")
if mibBuilder.loadTexts:
    caaTransformed.setDescription("This object represents the total number of successful transformations for FlashForward Objects.")
_CaaUntransformed_Type = Counter32
_CaaUntransformed_Object = MibTableColumn
caaUntransformed = _CaaUntransformed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1, 9),
    _CaaUntransformed_Type()
)
caaUntransformed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caaUntransformed.setStatus("current")
if mibBuilder.loadTexts:
    caaUntransformed.setUnits("transformations")
if mibBuilder.loadTexts:
    caaUntransformed.setDescription("This object represents the total number of unsuccessful transformations for FlashForward Objects.")
_CaaTransformedObjectRequests_Type = Counter32
_CaaTransformedObjectRequests_Object = MibTableColumn
caaTransformedObjectRequests = _CaaTransformedObjectRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1, 10),
    _CaaTransformedObjectRequests_Type()
)
caaTransformedObjectRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caaTransformedObjectRequests.setStatus("current")
if mibBuilder.loadTexts:
    caaTransformedObjectRequests.setUnits("requests")
if mibBuilder.loadTexts:
    caaTransformedObjectRequests.setDescription("This object represents the total number of HTTP requests (excluding the IMS requests) for the transformed FlashForward objects.")
_CaaTransformedObjectIMSRequests_Type = Counter32
_CaaTransformedObjectIMSRequests_Object = MibTableColumn
caaTransformedObjectIMSRequests = _CaaTransformedObjectIMSRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1, 11),
    _CaaTransformedObjectIMSRequests_Type()
)
caaTransformedObjectIMSRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caaTransformedObjectIMSRequests.setStatus("current")
if mibBuilder.loadTexts:
    caaTransformedObjectIMSRequests.setUnits("requests")
if mibBuilder.loadTexts:
    caaTransformedObjectIMSRequests.setDescription("This object represents the total number of IMS requests for those transformed FlashForward objects.")
_CaaStaticObjectHits_Type = Counter32
_CaaStaticObjectHits_Object = MibTableColumn
caaStaticObjectHits = _CaaStaticObjectHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1, 12),
    _CaaStaticObjectHits_Type()
)
caaStaticObjectHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caaStaticObjectHits.setStatus("current")
if mibBuilder.loadTexts:
    caaStaticObjectHits.setUnits("cache-hits")
if mibBuilder.loadTexts:
    caaStaticObjectHits.setDescription("This object represents the total number of cacheable objects served from the cache, excluding the '304' ('not modified') replies.")
_CaaStaticObjectHitSize_Type = Counter32
_CaaStaticObjectHitSize_Object = MibTableColumn
caaStaticObjectHitSize = _CaaStaticObjectHitSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1, 13),
    _CaaStaticObjectHitSize_Type()
)
caaStaticObjectHitSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caaStaticObjectHitSize.setStatus("current")
if mibBuilder.loadTexts:
    caaStaticObjectHitSize.setUnits("bytes")
if mibBuilder.loadTexts:
    caaStaticObjectHitSize.setDescription("This object represents the accumulated size (in bytes) of the cacheable objects served from the cache, excluding '304' ('not modified') replies.")
_CaaStaticObjectMisses_Type = Counter32
_CaaStaticObjectMisses_Object = MibTableColumn
caaStaticObjectMisses = _CaaStaticObjectMisses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1, 14),
    _CaaStaticObjectMisses_Type()
)
caaStaticObjectMisses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caaStaticObjectMisses.setStatus("current")
if mibBuilder.loadTexts:
    caaStaticObjectMisses.setUnits("cache-misses")
if mibBuilder.loadTexts:
    caaStaticObjectMisses.setDescription("This object represents the total number of cacheable objects not found in the cache.")
_CaaStaticObjectMissSize_Type = Counter32
_CaaStaticObjectMissSize_Object = MibTableColumn
caaStaticObjectMissSize = _CaaStaticObjectMissSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1, 15),
    _CaaStaticObjectMissSize_Type()
)
caaStaticObjectMissSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caaStaticObjectMissSize.setStatus("current")
if mibBuilder.loadTexts:
    caaStaticObjectMissSize.setUnits("bytes")
if mibBuilder.loadTexts:
    caaStaticObjectMissSize.setDescription("This object represents the accumulated size (in bytes) of the cacheable objects not found in the cache.")
_CaaRefreshHits_Type = Counter32
_CaaRefreshHits_Object = MibTableColumn
caaRefreshHits = _CaaRefreshHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1, 16),
    _CaaRefreshHits_Type()
)
caaRefreshHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caaRefreshHits.setStatus("current")
if mibBuilder.loadTexts:
    caaRefreshHits.setUnits("requests")
if mibBuilder.loadTexts:
    caaRefreshHits.setDescription("This object represents the total number of requests for stale objects that have the responses from the origin server as 'not modified'.")
_CaaIMSHits_Type = Counter32
_CaaIMSHits_Object = MibTableColumn
caaIMSHits = _CaaIMSHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1, 17),
    _CaaIMSHits_Type()
)
caaIMSHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caaIMSHits.setStatus("current")
if mibBuilder.loadTexts:
    caaIMSHits.setUnits("requests")
if mibBuilder.loadTexts:
    caaIMSHits.setDescription("This object represents the total number of IMS requests for valid copies of objects in the cache.")
_CaaIMSMisses_Type = Counter32
_CaaIMSMisses_Object = MibTableColumn
caaIMSMisses = _CaaIMSMisses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1, 18),
    _CaaIMSMisses_Type()
)
caaIMSMisses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caaIMSMisses.setStatus("current")
if mibBuilder.loadTexts:
    caaIMSMisses.setUnits("requests")
if mibBuilder.loadTexts:
    caaIMSMisses.setDescription("This object represents the total number of IMS requests for objects that either do not exist or are stale in the cache.")
_CaaDirectRequests_Type = Counter32
_CaaDirectRequests_Object = MibTableColumn
caaDirectRequests = _CaaDirectRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1, 19),
    _CaaDirectRequests_Type()
)
caaDirectRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caaDirectRequests.setStatus("current")
if mibBuilder.loadTexts:
    caaDirectRequests.setUnits("requests")
if mibBuilder.loadTexts:
    caaDirectRequests.setDescription("This object represents the total number of non-cacheable object requests.")
_CaaRequestSize_Type = Counter32
_CaaRequestSize_Object = MibTableColumn
caaRequestSize = _CaaRequestSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1, 20),
    _CaaRequestSize_Type()
)
caaRequestSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caaRequestSize.setStatus("current")
if mibBuilder.loadTexts:
    caaRequestSize.setUnits("bytes")
if mibBuilder.loadTexts:
    caaRequestSize.setDescription("This object represents the accumulated size (in bytes) of each requests, both for condensable and non-condensable.")
_CaaDeltaAbandons_Type = Counter32
_CaaDeltaAbandons_Object = MibTableColumn
caaDeltaAbandons = _CaaDeltaAbandons_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 1, 1, 1, 21),
    _CaaDeltaAbandons_Type()
)
caaDeltaAbandons.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caaDeltaAbandons.setStatus("current")
if mibBuilder.loadTexts:
    caaDeltaAbandons.setUnits("requests")
if mibBuilder.loadTexts:
    caaDeltaAbandons.setDescription("This object represents the total number of abandons of delta optimization requests.")
_CaaNotificationObjects_ObjectIdentity = ObjectIdentity
caaNotificationObjects = _CaaNotificationObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 2)
)


class _CaaStateChangeNotifEnabled_Type(TruthValue):
    """Custom type caaStateChangeNotifEnabled based on TruthValue"""
    defaultValue = 2


_CaaStateChangeNotifEnabled_Type.__name__ = "TruthValue"
_CaaStateChangeNotifEnabled_Object = MibScalar
caaStateChangeNotifEnabled = _CaaStateChangeNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 1, 2, 1),
    _CaaStateChangeNotifEnabled_Type()
)
caaStateChangeNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caaStateChangeNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    caaStateChangeNotifEnabled.setDescription("This object represents the status of generation of the caaStateChange notification in response to a change in the state of condenser. A value of 'true' indicates that the notification generation is enabled and the caaStateChange notification is to be generated when the state changes. A value of 'false' indicates that the notification generation is disabled. ")
_CaaMIBConformance_ObjectIdentity = ObjectIdentity
caaMIBConformance = _CaaMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 2)
)
_CaaMIBCompliances_ObjectIdentity = ObjectIdentity
caaMIBCompliances = _CaaMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 2, 1)
)
_CaaMIBGroups_ObjectIdentity = ObjectIdentity
caaMIBGroups = _CaaMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 2, 2)
)

# Managed Objects groups

caaMIBStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 2, 2, 1)
)
caaMIBStatsGroup.setObjects(
      *(("CISCO-APPLICATION-ACCELERATION-MIB", "caaState"),
        ("CISCO-APPLICATION-ACCELERATION-MIB", "caaRequests"),
        ("CISCO-APPLICATION-ACCELERATION-MIB", "caaNoncondensableRequests"),
        ("CISCO-APPLICATION-ACCELERATION-MIB", "caaRequestedObjectSize"),
        ("CISCO-APPLICATION-ACCELERATION-MIB", "caaFinalResponseSize"),
        ("CISCO-APPLICATION-ACCELERATION-MIB", "caaLastRestartedTime"),
        ("CISCO-APPLICATION-ACCELERATION-MIB", "caaTransformed"),
        ("CISCO-APPLICATION-ACCELERATION-MIB", "caaUntransformed"),
        ("CISCO-APPLICATION-ACCELERATION-MIB", "caaTransformedObjectRequests"),
        ("CISCO-APPLICATION-ACCELERATION-MIB", "caaTransformedObjectIMSRequests"),
        ("CISCO-APPLICATION-ACCELERATION-MIB", "caaStaticObjectHits"),
        ("CISCO-APPLICATION-ACCELERATION-MIB", "caaStaticObjectHitSize"),
        ("CISCO-APPLICATION-ACCELERATION-MIB", "caaStaticObjectMisses"),
        ("CISCO-APPLICATION-ACCELERATION-MIB", "caaStaticObjectMissSize"),
        ("CISCO-APPLICATION-ACCELERATION-MIB", "caaRefreshHits"),
        ("CISCO-APPLICATION-ACCELERATION-MIB", "caaIMSHits"),
        ("CISCO-APPLICATION-ACCELERATION-MIB", "caaIMSMisses"),
        ("CISCO-APPLICATION-ACCELERATION-MIB", "caaDirectRequests"),
        ("CISCO-APPLICATION-ACCELERATION-MIB", "caaRequestSize"),
        ("CISCO-APPLICATION-ACCELERATION-MIB", "caaDeltaAbandons"))
)
if mibBuilder.loadTexts:
    caaMIBStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    caaMIBStatsGroup.setDescription("This collection of objects represent the performance statistics for a condenser.")

caaMIBNotifObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 2, 2, 3)
)
caaMIBNotifObjectGroup.setObjects(
    ("CISCO-APPLICATION-ACCELERATION-MIB", "caaStateChangeNotifEnabled")
)
if mibBuilder.loadTexts:
    caaMIBNotifObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    caaMIBNotifObjectGroup.setDescription("This collection of objects represent the information carried by those condenser-related notifications generated by the system.")


# Notification objects

caaStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 0, 1)
)
caaStateChange.setObjects(
    ("CISCO-APPLICATION-ACCELERATION-MIB", "caaState")
)
if mibBuilder.loadTexts:
    caaStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caaStateChange.setDescription("This object represents the notification to be generated when a condenser undergoes a state change. caaState represents the new state of the condenser.")


# Notifications groups

caaMIBNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 2, 2, 2)
)
caaMIBNotificationsGroup.setObjects(
    ("CISCO-APPLICATION-ACCELERATION-MIB", "caaStateChange")
)
if mibBuilder.loadTexts:
    caaMIBNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caaMIBNotificationsGroup.setDescription("This collection of objects represent the notifications generated by the system to provide information about the condensers.")


# Agent capabilities


# Module compliance

caaMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 594, 2, 1, 1)
)
caaMIBCompliance.setObjects(
      *(("CISCO-APPLICATION-ACCELERATION-MIB", "caaMIBStatsGroup"),
        ("CISCO-APPLICATION-ACCELERATION-MIB", "caaMIBNotificationsGroup"),
        ("CISCO-APPLICATION-ACCELERATION-MIB", "caaMIBNotifObjectGroup"))
)
if mibBuilder.loadTexts:
    caaMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caaMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoApplicationAccelerationMIB module. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-APPLICATION-ACCELERATION-MIB",
    **{"CaaState": CaaState,
       "ciscoApplicationAccelerationMIB": ciscoApplicationAccelerationMIB,
       "caaMIBNotifications": caaMIBNotifications,
       "caaStateChange": caaStateChange,
       "caaMIBObjects": caaMIBObjects,
       "caaStats": caaStats,
       "caaStatTable": caaStatTable,
       "caaStatEntry": caaStatEntry,
       "caaPort": caaPort,
       "caaState": caaState,
       "caaRequests": caaRequests,
       "caaNoncondensableRequests": caaNoncondensableRequests,
       "caaRequestedObjectSize": caaRequestedObjectSize,
       "caaFinalResponseSize": caaFinalResponseSize,
       "caaLastRestartedTime": caaLastRestartedTime,
       "caaTransformed": caaTransformed,
       "caaUntransformed": caaUntransformed,
       "caaTransformedObjectRequests": caaTransformedObjectRequests,
       "caaTransformedObjectIMSRequests": caaTransformedObjectIMSRequests,
       "caaStaticObjectHits": caaStaticObjectHits,
       "caaStaticObjectHitSize": caaStaticObjectHitSize,
       "caaStaticObjectMisses": caaStaticObjectMisses,
       "caaStaticObjectMissSize": caaStaticObjectMissSize,
       "caaRefreshHits": caaRefreshHits,
       "caaIMSHits": caaIMSHits,
       "caaIMSMisses": caaIMSMisses,
       "caaDirectRequests": caaDirectRequests,
       "caaRequestSize": caaRequestSize,
       "caaDeltaAbandons": caaDeltaAbandons,
       "caaNotificationObjects": caaNotificationObjects,
       "caaStateChangeNotifEnabled": caaStateChangeNotifEnabled,
       "caaMIBConformance": caaMIBConformance,
       "caaMIBCompliances": caaMIBCompliances,
       "caaMIBCompliance": caaMIBCompliance,
       "caaMIBGroups": caaMIBGroups,
       "caaMIBStatsGroup": caaMIBStatsGroup,
       "caaMIBNotificationsGroup": caaMIBNotificationsGroup,
       "caaMIBNotifObjectGroup": caaMIBNotifObjectGroup}
)
