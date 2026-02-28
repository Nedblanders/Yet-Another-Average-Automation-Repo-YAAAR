# SNMP MIB module (NOTIFICATION-LOG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\NOTIFICATION-LOG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:36:09 2026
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

(SnmpAdminString,
 SnmpEngineID) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString",
    "SnmpEngineID")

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
 Opaque,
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
    "Opaque",
    "TimeTicks",
    "Unsigned32",
    "iso",
    "mib-2")

(DateAndTime,
 DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TAddress,
 TDomain,
 TextualConvention,
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TAddress",
    "TDomain",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

notificationLogMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 92)
)
if mibBuilder.loadTexts:
    notificationLogMIB.setRevisions(
        ("2000-11-27 00:00",)
    )
if mibBuilder.loadTexts:
    notificationLogMIB.setLastUpdated("200011270000Z")
if mibBuilder.loadTexts:
    notificationLogMIB.setOrganization("IETF Distributed Management Working Group")
if mibBuilder.loadTexts:
    notificationLogMIB.setContactInfo("Ramanathan Kavasseri Cisco Systems, Inc. 170 West Tasman Drive, San Jose CA 95134-1706. Phone: +1 408 527 2446 Email: ramk@cisco.com")
if mibBuilder.loadTexts:
    notificationLogMIB.setDescription("The MIB module for logging SNMP Notifications, that is, Traps and Informs.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_NotificationLogMIBObjects_ObjectIdentity = ObjectIdentity
notificationLogMIBObjects = _NotificationLogMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 92, 1)
)
_NlmConfig_ObjectIdentity = ObjectIdentity
nlmConfig = _NlmConfig_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 92, 1, 1)
)


class _NlmConfigGlobalEntryLimit_Type(Unsigned32):
    """Custom type nlmConfigGlobalEntryLimit based on Unsigned32"""
    defaultValue = 0


_NlmConfigGlobalEntryLimit_Type.__name__ = "Unsigned32"
_NlmConfigGlobalEntryLimit_Object = MibScalar
nlmConfigGlobalEntryLimit = _NlmConfigGlobalEntryLimit_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 1, 1),
    _NlmConfigGlobalEntryLimit_Type()
)
nlmConfigGlobalEntryLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    nlmConfigGlobalEntryLimit.setStatus("current")
if mibBuilder.loadTexts:
    nlmConfigGlobalEntryLimit.setDescription("The maximum number of notification entries that may be held in nlmLogTable for all nlmLogNames added together. A particular setting does not guarantee that much data can be held. If an application changes the limit while there are Notifications in the log, the oldest Notifications MUST be discarded to bring the log down to the new limit - thus the value of nlmConfigGlobalEntryLimit MUST take precedence over the values of nlmConfigGlobalAgeOut and nlmConfigLogEntryLimit, even if the Notification being discarded has been present for fewer minutes than the value of nlmConfigGlobalAgeOut, or if the named log has fewer entries than that specified in nlmConfigLogEntryLimit. A value of 0 means no limit. Please be aware that contention between multiple managers trying to set this object to different values MAY affect the reliability and completeness of data seen by each manager.")


class _NlmConfigGlobalAgeOut_Type(Unsigned32):
    """Custom type nlmConfigGlobalAgeOut based on Unsigned32"""
    defaultValue = 1440


_NlmConfigGlobalAgeOut_Type.__name__ = "Unsigned32"
_NlmConfigGlobalAgeOut_Object = MibScalar
nlmConfigGlobalAgeOut = _NlmConfigGlobalAgeOut_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 1, 2),
    _NlmConfigGlobalAgeOut_Type()
)
nlmConfigGlobalAgeOut.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    nlmConfigGlobalAgeOut.setStatus("current")
if mibBuilder.loadTexts:
    nlmConfigGlobalAgeOut.setUnits("minutes")
if mibBuilder.loadTexts:
    nlmConfigGlobalAgeOut.setDescription("The number of minutes a Notification SHOULD be kept in a log before it is automatically removed. If an application changes the value of nlmConfigGlobalAgeOut, Notifications older than the new time MAY be discarded to meet the new time. A value of 0 means no age out. Please be aware that contention between multiple managers trying to set this object to different values MAY affect the reliability and completeness of data seen by each manager.")
_NlmConfigLogTable_Object = MibTable
nlmConfigLogTable = _NlmConfigLogTable_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 1, 3)
)
if mibBuilder.loadTexts:
    nlmConfigLogTable.setStatus("current")
if mibBuilder.loadTexts:
    nlmConfigLogTable.setDescription("A table of logging control entries.")
_NlmConfigLogEntry_Object = MibTableRow
nlmConfigLogEntry = _NlmConfigLogEntry_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 1, 3, 1)
)
nlmConfigLogEntry.setIndexNames(
    (0, "NOTIFICATION-LOG-MIB", "nlmLogName"),
)
if mibBuilder.loadTexts:
    nlmConfigLogEntry.setStatus("current")
if mibBuilder.loadTexts:
    nlmConfigLogEntry.setDescription("A logging control entry. Depending on the entry's storage type entries may be supplied by the system or created and deleted by applications using nlmConfigLogEntryStatus.")


class _NlmLogName_Type(SnmpAdminString):
    """Custom type nlmLogName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_NlmLogName_Type.__name__ = "SnmpAdminString"
_NlmLogName_Object = MibTableColumn
nlmLogName = _NlmLogName_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 1, 3, 1, 1),
    _NlmLogName_Type()
)
nlmLogName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    nlmLogName.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogName.setDescription("The name of the log. An implementation may allow multiple named logs, up to some implementation-specific limit (which may be none). A zero-length log name is reserved for creation and deletion by the managed system, and MUST be used as the default log name by systems that do not support named logs.")


class _NlmConfigLogFilterName_Type(SnmpAdminString):
    """Custom type nlmConfigLogFilterName based on SnmpAdminString"""
    defaultHexValue = ""

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_NlmConfigLogFilterName_Type.__name__ = "SnmpAdminString"
_NlmConfigLogFilterName_Object = MibTableColumn
nlmConfigLogFilterName = _NlmConfigLogFilterName_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 1, 3, 1, 2),
    _NlmConfigLogFilterName_Type()
)
nlmConfigLogFilterName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nlmConfigLogFilterName.setStatus("current")
if mibBuilder.loadTexts:
    nlmConfigLogFilterName.setDescription("A value of snmpNotifyFilterProfileName as used as an index into the snmpNotifyFilterTable in the SNMP Notification MIB, specifying the locally or remotely originated Notifications to be filtered out and not logged in this log. A zero-length value or a name that does not identify an existing entry in snmpNotifyFilterTable indicate no Notifications are to be logged in this log.")


class _NlmConfigLogEntryLimit_Type(Unsigned32):
    """Custom type nlmConfigLogEntryLimit based on Unsigned32"""
    defaultValue = 0


_NlmConfigLogEntryLimit_Type.__name__ = "Unsigned32"
_NlmConfigLogEntryLimit_Object = MibTableColumn
nlmConfigLogEntryLimit = _NlmConfigLogEntryLimit_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 1, 3, 1, 3),
    _NlmConfigLogEntryLimit_Type()
)
nlmConfigLogEntryLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nlmConfigLogEntryLimit.setStatus("current")
if mibBuilder.loadTexts:
    nlmConfigLogEntryLimit.setDescription("The maximum number of notification entries that can be held in nlmLogTable for this named log. A particular setting does not guarantee that that much data can be held. If an application changes the limit while there are Notifications in the log, the oldest Notifications are discarded to bring the log down to the new limit. A value of 0 indicates no limit. Please be aware that contention between multiple managers trying to set this object to different values MAY affect the reliability and completeness of data seen by each manager.")


class _NlmConfigLogAdminStatus_Type(Integer32):
    """Custom type nlmConfigLogAdminStatus based on Integer32"""
    defaultValue = 1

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


_NlmConfigLogAdminStatus_Type.__name__ = "Integer32"
_NlmConfigLogAdminStatus_Object = MibTableColumn
nlmConfigLogAdminStatus = _NlmConfigLogAdminStatus_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 1, 3, 1, 4),
    _NlmConfigLogAdminStatus_Type()
)
nlmConfigLogAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nlmConfigLogAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    nlmConfigLogAdminStatus.setDescription("Control to enable or disable the log without otherwise disturbing the log's entry. Please be aware that contention between multiple managers trying to set this object to different values MAY affect the reliability and completeness of data seen by each manager.")


class _NlmConfigLogOperStatus_Type(Integer32):
    """Custom type nlmConfigLogOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 1),
          ("operational", 2),
          ("noFilter", 3))
    )


_NlmConfigLogOperStatus_Type.__name__ = "Integer32"
_NlmConfigLogOperStatus_Object = MibTableColumn
nlmConfigLogOperStatus = _NlmConfigLogOperStatus_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 1, 3, 1, 5),
    _NlmConfigLogOperStatus_Type()
)
nlmConfigLogOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmConfigLogOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    nlmConfigLogOperStatus.setDescription("The operational status of this log: disabled administratively disabled operational administratively enabled and working noFilter administratively enabled but either nlmConfigLogFilterName is zero length or does not name an existing entry in snmpNotifyFilterTable")
_NlmConfigLogStorageType_Type = StorageType
_NlmConfigLogStorageType_Object = MibTableColumn
nlmConfigLogStorageType = _NlmConfigLogStorageType_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 1, 3, 1, 6),
    _NlmConfigLogStorageType_Type()
)
nlmConfigLogStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nlmConfigLogStorageType.setStatus("current")
if mibBuilder.loadTexts:
    nlmConfigLogStorageType.setDescription("The storage type of this conceptual row.")
_NlmConfigLogEntryStatus_Type = RowStatus
_NlmConfigLogEntryStatus_Object = MibTableColumn
nlmConfigLogEntryStatus = _NlmConfigLogEntryStatus_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 1, 3, 1, 7),
    _NlmConfigLogEntryStatus_Type()
)
nlmConfigLogEntryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nlmConfigLogEntryStatus.setStatus("current")
if mibBuilder.loadTexts:
    nlmConfigLogEntryStatus.setDescription("Control for creating and deleting entries. Entries may be modified while active. For non-null-named logs, the managed system records the security credentials from the request that sets nlmConfigLogStatus to 'active' and uses that identity to apply access control to the objects in the Notification to decide if that Notification may be logged.")
_NlmStats_ObjectIdentity = ObjectIdentity
nlmStats = _NlmStats_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 92, 1, 2)
)
_NlmStatsGlobalNotificationsLogged_Type = Counter32
_NlmStatsGlobalNotificationsLogged_Object = MibScalar
nlmStatsGlobalNotificationsLogged = _NlmStatsGlobalNotificationsLogged_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 2, 1),
    _NlmStatsGlobalNotificationsLogged_Type()
)
nlmStatsGlobalNotificationsLogged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmStatsGlobalNotificationsLogged.setStatus("current")
if mibBuilder.loadTexts:
    nlmStatsGlobalNotificationsLogged.setUnits("notifications")
if mibBuilder.loadTexts:
    nlmStatsGlobalNotificationsLogged.setDescription("The number of Notifications put into the nlmLogTable. This counts a Notification once for each log entry, so a Notification put into multiple logs is counted multiple times.")
_NlmStatsGlobalNotificationsBumped_Type = Counter32
_NlmStatsGlobalNotificationsBumped_Object = MibScalar
nlmStatsGlobalNotificationsBumped = _NlmStatsGlobalNotificationsBumped_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 2, 2),
    _NlmStatsGlobalNotificationsBumped_Type()
)
nlmStatsGlobalNotificationsBumped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmStatsGlobalNotificationsBumped.setStatus("current")
if mibBuilder.loadTexts:
    nlmStatsGlobalNotificationsBumped.setUnits("notifications")
if mibBuilder.loadTexts:
    nlmStatsGlobalNotificationsBumped.setDescription("The number of log entries discarded to make room for a new entry due to lack of resources or the value of nlmConfigGlobalEntryLimit or nlmConfigLogEntryLimit. This does not include entries discarded due to the value of nlmConfigGlobalAgeOut.")
_NlmStatsLogTable_Object = MibTable
nlmStatsLogTable = _NlmStatsLogTable_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 2, 3)
)
if mibBuilder.loadTexts:
    nlmStatsLogTable.setStatus("current")
if mibBuilder.loadTexts:
    nlmStatsLogTable.setDescription("A table of Notification log statistics entries.")
_NlmStatsLogEntry_Object = MibTableRow
nlmStatsLogEntry = _NlmStatsLogEntry_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 2, 3, 1)
)
if mibBuilder.loadTexts:
    nlmStatsLogEntry.setStatus("current")
if mibBuilder.loadTexts:
    nlmStatsLogEntry.setDescription("A Notification log statistics entry.")
_NlmStatsLogNotificationsLogged_Type = Counter32
_NlmStatsLogNotificationsLogged_Object = MibTableColumn
nlmStatsLogNotificationsLogged = _NlmStatsLogNotificationsLogged_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 2, 3, 1, 1),
    _NlmStatsLogNotificationsLogged_Type()
)
nlmStatsLogNotificationsLogged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmStatsLogNotificationsLogged.setStatus("current")
if mibBuilder.loadTexts:
    nlmStatsLogNotificationsLogged.setUnits("notifications")
if mibBuilder.loadTexts:
    nlmStatsLogNotificationsLogged.setDescription("The number of Notifications put in this named log.")
_NlmStatsLogNotificationsBumped_Type = Counter32
_NlmStatsLogNotificationsBumped_Object = MibTableColumn
nlmStatsLogNotificationsBumped = _NlmStatsLogNotificationsBumped_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 2, 3, 1, 2),
    _NlmStatsLogNotificationsBumped_Type()
)
nlmStatsLogNotificationsBumped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmStatsLogNotificationsBumped.setStatus("current")
if mibBuilder.loadTexts:
    nlmStatsLogNotificationsBumped.setUnits("notifications")
if mibBuilder.loadTexts:
    nlmStatsLogNotificationsBumped.setDescription("The number of log entries discarded from this named log to make room for a new entry due to lack of resources or the value of nlmConfigGlobalEntryLimit or nlmConfigLogEntryLimit. This does not include entries discarded due to the value of nlmConfigGlobalAgeOut.")
_NlmLog_ObjectIdentity = ObjectIdentity
nlmLog = _NlmLog_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 92, 1, 3)
)
_NlmLogTable_Object = MibTable
nlmLogTable = _NlmLogTable_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 1)
)
if mibBuilder.loadTexts:
    nlmLogTable.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogTable.setDescription("A table of Notification log entries. It is an implementation-specific matter whether entries in this table are preserved across initializations of the management system. In general one would expect that they are not. Note that keeping entries across initializations of the management system leads to some confusion with counters and TimeStamps, since both of those are based on sysUpTime, which resets on management initialization. In this situation, counters apply only after the reset and nlmLogTime for entries made before the reset MUST be set to 0.")
_NlmLogEntry_Object = MibTableRow
nlmLogEntry = _NlmLogEntry_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 1, 1)
)
nlmLogEntry.setIndexNames(
    (0, "NOTIFICATION-LOG-MIB", "nlmLogName"),
    (0, "NOTIFICATION-LOG-MIB", "nlmLogIndex"),
)
if mibBuilder.loadTexts:
    nlmLogEntry.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogEntry.setDescription("A Notification log entry. Entries appear in this table when Notifications occur and pass filtering by nlmConfigLogFilterName and access control. They are removed to make way for new entries due to lack of resources or the values of nlmConfigGlobalEntryLimit, nlmConfigGlobalAgeOut, or nlmConfigLogEntryLimit. If adding an entry would exceed nlmConfigGlobalEntryLimit or system resources in general, the oldest entry in any log SHOULD be removed to make room for the new one. If adding an entry would exceed nlmConfigLogEntryLimit the oldest entry in that log SHOULD be removed to make room for the new one. Before the managed system puts a locally-generated Notification into a non-null-named log it assures that the creator of the log has access to the information in the Notification. If not it does not log that Notification in that log.")


class _NlmLogIndex_Type(Unsigned32):
    """Custom type nlmLogIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_NlmLogIndex_Type.__name__ = "Unsigned32"
_NlmLogIndex_Object = MibTableColumn
nlmLogIndex = _NlmLogIndex_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 1, 1, 1),
    _NlmLogIndex_Type()
)
nlmLogIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    nlmLogIndex.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogIndex.setDescription("A monotonically increasing integer for the sole purpose of indexing entries within the named log. When it reaches the maximum value, an extremely unlikely event, the agent wraps the value back to 1.")
_NlmLogTime_Type = TimeStamp
_NlmLogTime_Object = MibTableColumn
nlmLogTime = _NlmLogTime_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 1, 1, 2),
    _NlmLogTime_Type()
)
nlmLogTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmLogTime.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogTime.setDescription("The value of sysUpTime when the entry was placed in the log. If the entry occurred before the most recent management system initialization this object value MUST be set to zero.")
_NlmLogDateAndTime_Type = DateAndTime
_NlmLogDateAndTime_Object = MibTableColumn
nlmLogDateAndTime = _NlmLogDateAndTime_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 1, 1, 3),
    _NlmLogDateAndTime_Type()
)
nlmLogDateAndTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmLogDateAndTime.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogDateAndTime.setDescription("The local date and time when the entry was logged, instantiated only by systems that have date and time capability.")
_NlmLogEngineID_Type = SnmpEngineID
_NlmLogEngineID_Object = MibTableColumn
nlmLogEngineID = _NlmLogEngineID_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 1, 1, 4),
    _NlmLogEngineID_Type()
)
nlmLogEngineID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmLogEngineID.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogEngineID.setDescription("The identification of the SNMP engine at which the Notification originated. If the log can contain Notifications from only one engine or the Trap is in SNMPv1 format, this object is a zero-length string.")
_NlmLogEngineTAddress_Type = TAddress
_NlmLogEngineTAddress_Object = MibTableColumn
nlmLogEngineTAddress = _NlmLogEngineTAddress_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 1, 1, 5),
    _NlmLogEngineTAddress_Type()
)
nlmLogEngineTAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmLogEngineTAddress.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogEngineTAddress.setDescription("The transport service address of the SNMP engine from which the Notification was received, formatted according to the corresponding value of nlmLogEngineTDomain. This is used to identify the source of an SNMPv1 trap, since an nlmLogEngineId cannot be extracted from the SNMPv1 trap pdu. This object MUST always be instantiated, even if the log can contain Notifications from only one engine. Please be aware that the nlmLogEngineTAddress may not uniquely identify the SNMP engine from which the Notification was received. For example, if an SNMP engine uses DHCP or NAT to obtain ip addresses, the address it uses may be shared with other network devices, and hence will not uniquely identify the SNMP engine.")
_NlmLogEngineTDomain_Type = TDomain
_NlmLogEngineTDomain_Object = MibTableColumn
nlmLogEngineTDomain = _NlmLogEngineTDomain_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 1, 1, 6),
    _NlmLogEngineTDomain_Type()
)
nlmLogEngineTDomain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmLogEngineTDomain.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogEngineTDomain.setDescription("Indicates the kind of transport service by which a Notification was received from an SNMP engine. nlmLogEngineTAddress contains the transport service address of the SNMP engine from which this Notification was received. Possible values for this object are presently found in the Transport Mappings for SNMPv2 document (RFC 1906 [8]).")
_NlmLogContextEngineID_Type = SnmpEngineID
_NlmLogContextEngineID_Object = MibTableColumn
nlmLogContextEngineID = _NlmLogContextEngineID_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 1, 1, 7),
    _NlmLogContextEngineID_Type()
)
nlmLogContextEngineID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmLogContextEngineID.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogContextEngineID.setDescription("If the Notification was received in a protocol which has a contextEngineID element like SNMPv3, this object has that value. Otherwise its value is a zero-length string.")
_NlmLogContextName_Type = SnmpAdminString
_NlmLogContextName_Object = MibTableColumn
nlmLogContextName = _NlmLogContextName_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 1, 1, 8),
    _NlmLogContextName_Type()
)
nlmLogContextName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmLogContextName.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogContextName.setDescription("The name of the SNMP MIB context from which the Notification came. For SNMPv1 Traps this is the community string from the Trap.")
_NlmLogNotificationID_Type = ObjectIdentifier
_NlmLogNotificationID_Object = MibTableColumn
nlmLogNotificationID = _NlmLogNotificationID_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 1, 1, 9),
    _NlmLogNotificationID_Type()
)
nlmLogNotificationID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmLogNotificationID.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogNotificationID.setDescription("The NOTIFICATION-TYPE object identifier of the Notification that occurred.")
_NlmLogVariableTable_Object = MibTable
nlmLogVariableTable = _NlmLogVariableTable_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 2)
)
if mibBuilder.loadTexts:
    nlmLogVariableTable.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogVariableTable.setDescription("A table of variables to go with Notification log entries.")
_NlmLogVariableEntry_Object = MibTableRow
nlmLogVariableEntry = _NlmLogVariableEntry_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 2, 1)
)
nlmLogVariableEntry.setIndexNames(
    (0, "NOTIFICATION-LOG-MIB", "nlmLogName"),
    (0, "NOTIFICATION-LOG-MIB", "nlmLogIndex"),
    (0, "NOTIFICATION-LOG-MIB", "nlmLogVariableIndex"),
)
if mibBuilder.loadTexts:
    nlmLogVariableEntry.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogVariableEntry.setDescription("A Notification log entry variable. Entries appear in this table when there are variables in the varbind list of a Notification in nlmLogTable.")


class _NlmLogVariableIndex_Type(Unsigned32):
    """Custom type nlmLogVariableIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_NlmLogVariableIndex_Type.__name__ = "Unsigned32"
_NlmLogVariableIndex_Object = MibTableColumn
nlmLogVariableIndex = _NlmLogVariableIndex_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 2, 1, 1),
    _NlmLogVariableIndex_Type()
)
nlmLogVariableIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    nlmLogVariableIndex.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogVariableIndex.setDescription("A monotonically increasing integer, starting at 1 for a given nlmLogIndex, for indexing variables within the logged Notification.")
_NlmLogVariableID_Type = ObjectIdentifier
_NlmLogVariableID_Object = MibTableColumn
nlmLogVariableID = _NlmLogVariableID_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 2, 1, 2),
    _NlmLogVariableID_Type()
)
nlmLogVariableID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmLogVariableID.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogVariableID.setDescription("The variable's object identifier.")


class _NlmLogVariableValueType_Type(Integer32):
    """Custom type nlmLogVariableValueType based on Integer32"""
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
              8,
              9)
        )
    )
    namedValues = NamedValues(
        *(("counter32", 1),
          ("unsigned32", 2),
          ("timeTicks", 3),
          ("integer32", 4),
          ("ipAddress", 5),
          ("octetString", 6),
          ("objectId", 7),
          ("counter64", 8),
          ("opaque", 9))
    )


_NlmLogVariableValueType_Type.__name__ = "Integer32"
_NlmLogVariableValueType_Object = MibTableColumn
nlmLogVariableValueType = _NlmLogVariableValueType_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 2, 1, 3),
    _NlmLogVariableValueType_Type()
)
nlmLogVariableValueType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmLogVariableValueType.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogVariableValueType.setDescription("The type of the value. One and only one of the value objects that follow must be instantiated, based on this type.")
_NlmLogVariableCounter32Val_Type = Counter32
_NlmLogVariableCounter32Val_Object = MibTableColumn
nlmLogVariableCounter32Val = _NlmLogVariableCounter32Val_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 2, 1, 4),
    _NlmLogVariableCounter32Val_Type()
)
nlmLogVariableCounter32Val.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmLogVariableCounter32Val.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogVariableCounter32Val.setDescription("The value when nlmLogVariableType is 'counter32'.")
_NlmLogVariableUnsigned32Val_Type = Unsigned32
_NlmLogVariableUnsigned32Val_Object = MibTableColumn
nlmLogVariableUnsigned32Val = _NlmLogVariableUnsigned32Val_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 2, 1, 5),
    _NlmLogVariableUnsigned32Val_Type()
)
nlmLogVariableUnsigned32Val.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmLogVariableUnsigned32Val.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogVariableUnsigned32Val.setDescription("The value when nlmLogVariableType is 'unsigned32'.")
_NlmLogVariableTimeTicksVal_Type = TimeTicks
_NlmLogVariableTimeTicksVal_Object = MibTableColumn
nlmLogVariableTimeTicksVal = _NlmLogVariableTimeTicksVal_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 2, 1, 6),
    _NlmLogVariableTimeTicksVal_Type()
)
nlmLogVariableTimeTicksVal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmLogVariableTimeTicksVal.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogVariableTimeTicksVal.setDescription("The value when nlmLogVariableType is 'timeTicks'.")
_NlmLogVariableInteger32Val_Type = Integer32
_NlmLogVariableInteger32Val_Object = MibTableColumn
nlmLogVariableInteger32Val = _NlmLogVariableInteger32Val_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 2, 1, 7),
    _NlmLogVariableInteger32Val_Type()
)
nlmLogVariableInteger32Val.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmLogVariableInteger32Val.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogVariableInteger32Val.setDescription("The value when nlmLogVariableType is 'integer32'.")
_NlmLogVariableOctetStringVal_Type = OctetString
_NlmLogVariableOctetStringVal_Object = MibTableColumn
nlmLogVariableOctetStringVal = _NlmLogVariableOctetStringVal_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 2, 1, 8),
    _NlmLogVariableOctetStringVal_Type()
)
nlmLogVariableOctetStringVal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmLogVariableOctetStringVal.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogVariableOctetStringVal.setDescription("The value when nlmLogVariableType is 'octetString'.")
_NlmLogVariableIpAddressVal_Type = IpAddress
_NlmLogVariableIpAddressVal_Object = MibTableColumn
nlmLogVariableIpAddressVal = _NlmLogVariableIpAddressVal_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 2, 1, 9),
    _NlmLogVariableIpAddressVal_Type()
)
nlmLogVariableIpAddressVal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmLogVariableIpAddressVal.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogVariableIpAddressVal.setDescription("The value when nlmLogVariableType is 'ipAddress'. Although this seems to be unfriendly for IPv6, we have to recognize that there are a number of older MIBs that do contain an IPv4 format address, known as IpAddress. IPv6 addresses are represented using TAddress or InetAddress, and so the underlying datatype is OCTET STRING, and their value would be stored in the nlmLogVariableOctetStringVal column.")
_NlmLogVariableOidVal_Type = ObjectIdentifier
_NlmLogVariableOidVal_Object = MibTableColumn
nlmLogVariableOidVal = _NlmLogVariableOidVal_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 2, 1, 10),
    _NlmLogVariableOidVal_Type()
)
nlmLogVariableOidVal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmLogVariableOidVal.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogVariableOidVal.setDescription("The value when nlmLogVariableType is 'objectId'.")
_NlmLogVariableCounter64Val_Type = Counter64
_NlmLogVariableCounter64Val_Object = MibTableColumn
nlmLogVariableCounter64Val = _NlmLogVariableCounter64Val_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 2, 1, 11),
    _NlmLogVariableCounter64Val_Type()
)
nlmLogVariableCounter64Val.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmLogVariableCounter64Val.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogVariableCounter64Val.setDescription("The value when nlmLogVariableType is 'counter64'.")
_NlmLogVariableOpaqueVal_Type = OctetString
_NlmLogVariableOpaqueVal_Object = MibTableColumn
nlmLogVariableOpaqueVal = _NlmLogVariableOpaqueVal_Object(
    (1, 3, 6, 1, 2, 1, 92, 1, 3, 2, 1, 12),
    _NlmLogVariableOpaqueVal_Type()
)
nlmLogVariableOpaqueVal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nlmLogVariableOpaqueVal.setStatus("current")
if mibBuilder.loadTexts:
    nlmLogVariableOpaqueVal.setDescription("The value when nlmLogVariableType is 'opaque'.")
_NotificationLogMIBConformance_ObjectIdentity = ObjectIdentity
notificationLogMIBConformance = _NotificationLogMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 92, 3)
)
_NotificationLogMIBCompliances_ObjectIdentity = ObjectIdentity
notificationLogMIBCompliances = _NotificationLogMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 92, 3, 1)
)
_NotificationLogMIBGroups_ObjectIdentity = ObjectIdentity
notificationLogMIBGroups = _NotificationLogMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 92, 3, 2)
)
nlmConfigLogEntry.registerAugmentions(
    ("NOTIFICATION-LOG-MIB",
     "nlmStatsLogEntry")
)
nlmStatsLogEntry.setIndexNames(*nlmConfigLogEntry.getIndexNames())

# Managed Objects groups

notificationLogConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 92, 3, 2, 1)
)
notificationLogConfigGroup.setObjects(
      *(("NOTIFICATION-LOG-MIB", "nlmConfigGlobalEntryLimit"),
        ("NOTIFICATION-LOG-MIB", "nlmConfigGlobalAgeOut"),
        ("NOTIFICATION-LOG-MIB", "nlmConfigLogFilterName"),
        ("NOTIFICATION-LOG-MIB", "nlmConfigLogEntryLimit"),
        ("NOTIFICATION-LOG-MIB", "nlmConfigLogAdminStatus"),
        ("NOTIFICATION-LOG-MIB", "nlmConfigLogOperStatus"),
        ("NOTIFICATION-LOG-MIB", "nlmConfigLogStorageType"),
        ("NOTIFICATION-LOG-MIB", "nlmConfigLogEntryStatus"))
)
if mibBuilder.loadTexts:
    notificationLogConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    notificationLogConfigGroup.setDescription("Notification log configuration management.")

notificationLogStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 92, 3, 2, 2)
)
notificationLogStatsGroup.setObjects(
      *(("NOTIFICATION-LOG-MIB", "nlmStatsGlobalNotificationsLogged"),
        ("NOTIFICATION-LOG-MIB", "nlmStatsGlobalNotificationsBumped"),
        ("NOTIFICATION-LOG-MIB", "nlmStatsLogNotificationsLogged"),
        ("NOTIFICATION-LOG-MIB", "nlmStatsLogNotificationsBumped"))
)
if mibBuilder.loadTexts:
    notificationLogStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    notificationLogStatsGroup.setDescription("Notification log statistics.")

notificationLogLogGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 92, 3, 2, 3)
)
notificationLogLogGroup.setObjects(
      *(("NOTIFICATION-LOG-MIB", "nlmLogTime"),
        ("NOTIFICATION-LOG-MIB", "nlmLogEngineID"),
        ("NOTIFICATION-LOG-MIB", "nlmLogEngineTAddress"),
        ("NOTIFICATION-LOG-MIB", "nlmLogEngineTDomain"),
        ("NOTIFICATION-LOG-MIB", "nlmLogContextEngineID"),
        ("NOTIFICATION-LOG-MIB", "nlmLogContextName"),
        ("NOTIFICATION-LOG-MIB", "nlmLogNotificationID"),
        ("NOTIFICATION-LOG-MIB", "nlmLogVariableID"),
        ("NOTIFICATION-LOG-MIB", "nlmLogVariableValueType"),
        ("NOTIFICATION-LOG-MIB", "nlmLogVariableCounter32Val"),
        ("NOTIFICATION-LOG-MIB", "nlmLogVariableUnsigned32Val"),
        ("NOTIFICATION-LOG-MIB", "nlmLogVariableTimeTicksVal"),
        ("NOTIFICATION-LOG-MIB", "nlmLogVariableInteger32Val"),
        ("NOTIFICATION-LOG-MIB", "nlmLogVariableOctetStringVal"),
        ("NOTIFICATION-LOG-MIB", "nlmLogVariableIpAddressVal"),
        ("NOTIFICATION-LOG-MIB", "nlmLogVariableOidVal"),
        ("NOTIFICATION-LOG-MIB", "nlmLogVariableCounter64Val"),
        ("NOTIFICATION-LOG-MIB", "nlmLogVariableOpaqueVal"))
)
if mibBuilder.loadTexts:
    notificationLogLogGroup.setStatus("current")
if mibBuilder.loadTexts:
    notificationLogLogGroup.setDescription("Notification log data.")

notificationLogDateGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 92, 3, 2, 4)
)
notificationLogDateGroup.setObjects(
    ("NOTIFICATION-LOG-MIB", "nlmLogDateAndTime")
)
if mibBuilder.loadTexts:
    notificationLogDateGroup.setStatus("current")
if mibBuilder.loadTexts:
    notificationLogDateGroup.setDescription("Conditionally mandatory notification log data. This group is mandatory on systems that keep wall clock date and time and should not be implemented on systems that do not have a wall clock date.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

notificationLogMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 92, 3, 1, 1)
)
notificationLogMIBCompliance.setObjects(
      *(("NOTIFICATION-LOG-MIB", "notificationLogConfigGroup"),
        ("NOTIFICATION-LOG-MIB", "notificationLogStatsGroup"),
        ("NOTIFICATION-LOG-MIB", "notificationLogLogGroup"))
)
if mibBuilder.loadTexts:
    notificationLogMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    notificationLogMIBCompliance.setDescription("The compliance statement for entities which implement the Notification Log MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "NOTIFICATION-LOG-MIB",
    **{"notificationLogMIB": notificationLogMIB,
       "notificationLogMIBObjects": notificationLogMIBObjects,
       "nlmConfig": nlmConfig,
       "nlmConfigGlobalEntryLimit": nlmConfigGlobalEntryLimit,
       "nlmConfigGlobalAgeOut": nlmConfigGlobalAgeOut,
       "nlmConfigLogTable": nlmConfigLogTable,
       "nlmConfigLogEntry": nlmConfigLogEntry,
       "nlmLogName": nlmLogName,
       "nlmConfigLogFilterName": nlmConfigLogFilterName,
       "nlmConfigLogEntryLimit": nlmConfigLogEntryLimit,
       "nlmConfigLogAdminStatus": nlmConfigLogAdminStatus,
       "nlmConfigLogOperStatus": nlmConfigLogOperStatus,
       "nlmConfigLogStorageType": nlmConfigLogStorageType,
       "nlmConfigLogEntryStatus": nlmConfigLogEntryStatus,
       "nlmStats": nlmStats,
       "nlmStatsGlobalNotificationsLogged": nlmStatsGlobalNotificationsLogged,
       "nlmStatsGlobalNotificationsBumped": nlmStatsGlobalNotificationsBumped,
       "nlmStatsLogTable": nlmStatsLogTable,
       "nlmStatsLogEntry": nlmStatsLogEntry,
       "nlmStatsLogNotificationsLogged": nlmStatsLogNotificationsLogged,
       "nlmStatsLogNotificationsBumped": nlmStatsLogNotificationsBumped,
       "nlmLog": nlmLog,
       "nlmLogTable": nlmLogTable,
       "nlmLogEntry": nlmLogEntry,
       "nlmLogIndex": nlmLogIndex,
       "nlmLogTime": nlmLogTime,
       "nlmLogDateAndTime": nlmLogDateAndTime,
       "nlmLogEngineID": nlmLogEngineID,
       "nlmLogEngineTAddress": nlmLogEngineTAddress,
       "nlmLogEngineTDomain": nlmLogEngineTDomain,
       "nlmLogContextEngineID": nlmLogContextEngineID,
       "nlmLogContextName": nlmLogContextName,
       "nlmLogNotificationID": nlmLogNotificationID,
       "nlmLogVariableTable": nlmLogVariableTable,
       "nlmLogVariableEntry": nlmLogVariableEntry,
       "nlmLogVariableIndex": nlmLogVariableIndex,
       "nlmLogVariableID": nlmLogVariableID,
       "nlmLogVariableValueType": nlmLogVariableValueType,
       "nlmLogVariableCounter32Val": nlmLogVariableCounter32Val,
       "nlmLogVariableUnsigned32Val": nlmLogVariableUnsigned32Val,
       "nlmLogVariableTimeTicksVal": nlmLogVariableTimeTicksVal,
       "nlmLogVariableInteger32Val": nlmLogVariableInteger32Val,
       "nlmLogVariableOctetStringVal": nlmLogVariableOctetStringVal,
       "nlmLogVariableIpAddressVal": nlmLogVariableIpAddressVal,
       "nlmLogVariableOidVal": nlmLogVariableOidVal,
       "nlmLogVariableCounter64Val": nlmLogVariableCounter64Val,
       "nlmLogVariableOpaqueVal": nlmLogVariableOpaqueVal,
       "notificationLogMIBConformance": notificationLogMIBConformance,
       "notificationLogMIBCompliances": notificationLogMIBCompliances,
       "notificationLogMIBCompliance": notificationLogMIBCompliance,
       "notificationLogMIBGroups": notificationLogMIBGroups,
       "notificationLogConfigGroup": notificationLogConfigGroup,
       "notificationLogStatsGroup": notificationLogStatsGroup,
       "notificationLogLogGroup": notificationLogLogGroup,
       "notificationLogDateGroup": notificationLogDateGroup}
)
