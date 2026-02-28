# SNMP MIB module (CISCO-ERM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ERM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:16:24 2026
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

(PhysicalIndex,
 entPhysicalIndex) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "PhysicalIndex",
    "entPhysicalIndex")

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
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoErmMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 510)
)
if mibBuilder.loadTexts:
    ciscoErmMIB.setRevisions(
        ("2006-02-11 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoErmMIB.setLastUpdated("200602110000Z")
if mibBuilder.loadTexts:
    ciscoErmMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoErmMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, California 95134-1706 E-mail: cs-erm@cisco.com")
if mibBuilder.loadTexts:
    ciscoErmMIB.setDescription("Cisco Embedded Resource Manager (ERM) MIB. The Embedded Resource Manager (ERM) is a framework which helps in effectively managing resources such as cpu, memory, buffers, etc. There are two important scenarios where the ERM framework would be useful: 1. Resource Depletion - how to gracefully handle a situation where the system runs out of a finite resource. 2. Resource Separation - how to share resources fairly between different entities in the system such that activity of one entity does not adversely affect others. The ERM framework has the following entities: 1. Resource Owner Resource Owner (RO) provides resources to one or more resource users. Example: cpu, memory and buffer. The resource owner doesn't mean the physical resource. For example, 'memory' resource owner would actually mean the memory manager rather than the physical memory. 2. Resource User Type Resource User Type (RUT) is a template which defines a set of resource owners from where resources can be obtained by any of the resource users instantiated from the resource user type. 3. Resource User Resource User (RU) is a logical entity or application that consumes one or more resources. Resource users are instantiated from the Resource User Type. Resource user can also be called as 'instance of a resource user type'. A resource user registers with a resource user type and thus it is indirectly registered with all resource owners defined by the resource user type. 4. Resource User Group Resource User Group (RG) is a logical entity which contains group of resource users. It would hence forth be referred as Resource Group. In some cases (for example, multiple users with same name), user may want to set threshold value for sum of resource utilized by a group of resource users. In such case, those resource users can be grouped/added under a resource group. Then, user can apply a resource policy to the resource group. 5. Resource Usage Monitor This is also called as Resource Monitor (RM). The resource monitor is a logical entity or application that monitors resource owner, resource user, resource policy and resource owner <-> resource user relationship. When any applied resource policy is violated, all resource monitors monitoring the resource policy will be notified and the resource monitor can take appropriate action based on the resource owner and resource user attributes. The ERM framework allows three types of thresholding: 1) System Global Thresholding When total utilization of a resource exceeds the applied global rising threshold value, all resource users which consume resources from the concerned resource owner are notified to take appropriate action. The notification order is determined by priority of the resource users. Resource users with a lower priority are notified first, so as to enable lower priority resource users to reduce its resource consumption prior to any higher priority resource users. This order prevents higher priority resource users to start freeing up their resource, thereby not affecting their performance. 2) User Local Thresholding When utilization of a resource by a specific resource user exceeds the applied user local rising threshold value, a notification is sent *only* to the concerned resource user. The user local thresholding method can be used to prevent a resource user from monopolizing any available resources. 3) Per User Global Thresholding When total utilization of a resource exceeds the applied per user global rising threshold value, a notification is sent *only* to the concerned resource user. Each resource user can have its own per user global threshold value (per resource owner). Per User Global Thresholding is similar to System Global Thresholding, except that notification for Per User Global Threshold violation is sent only to the corresponding resource user. The main purpose of the Per User Global Thresholding is that a resource user can take preventive actions based on the global resource utilization of a resource. The Embedded Resource Manager (ERM) framework allows applying and monitoring threshold limit for usage of resources such as cpu, memory, buffer, etc. Exceeding any applied rising threshold value will trigger an 'up' notification to relevant resource user(s) and resource monitor(s) based on the type of violated resource policy. After the 'up' notification, if the utilization goes below the falling threshold value, a 'down' notification will be sent to the resource user(s) and resource monitor(s). The 'up' and 'down' notifications do not mean the SNMP notifications/traps. Rising threshold value and falling threshold value should be different to avoid flapping. The ERM framework enables configuration of resource policy in which rising/falling threshold values for a set of resource owners can be specified. There are two types of resource policies which can be configured. 1) Global Resource Policy There can be only one global resource policy applied in the system at any point of time, though multiple global resource policies can be configured. On violation of a applied global resource policy, all resource users (which consume resources from the concerned resource owner) and resource monitors (which watch the concerned resource owner) will be notified to take appropriate action. 2) Local Resource Policy The local resource policy is configured for a specific resource user type. This policy can be applied for a resource user (or group) of the same resource user type. A local resource policy can be applied for more than one resource users (or groups). Both user local thresholding and per user global thresholding can be configured under a local resource policy. On violation of any local resource policy, only those resource users on which the violated resource policy was applied, will be notified in order to take appropriate action. Whenever a resource is consumed, current utilization of the resource will be compared against the applied rising threshold value. The ERM framework provides a mechanism to send notifications to resource user(s) and resource monitor(s) whenever resource utilization exceeds any applied rising threshold value or falls below any applied falling threshold value. In such situations, the resource user(s) can take appropriate corrective action (for example, limiting or avoiding resource consumption). Thus, the ERM framework helps in preventing catastrophic system failures caused by high levels of resource depletion. The ERM framework can be extended to all kinds of resources (for example, incoming control plane packets) that need to be managed. The ERM MIB module facilitates the following operations: 1. Getting information about all the above mentioned ERM entities available in a managed system. 2. Creating/modifying/removing a resource policy. 3. Creating/modifying/removing a threshold configuration for a particular resource policy. 4. Creating/removing a resource group. 5. Adding/removing a resource user to/from a particular resource group. 6. Applying global resource policy. 7. Applying local resource policy for a resource user or resource group.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CermSubEntityId(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This indicates the sub-entity identifier. If a physical entity has multiple logical processing entities and these entities have its own set of resources, we use sub-entities to uniquely identiy these logical processing entities. For example, if each process in the system has separate memory address space (i.e. memory address space is not shared between processes), then each process can be considered as a separate logical processing entity. In such cases, the sub-entity identifier can be used to distinguish an ERM entity in one logical processing entity from others. Each sub-entity (i.e. logical processing entity) might have its own set of resources owners, resource user types, resource users, resource groups and resource monitors. If the system doesn't have more than one logical processing entities, then sub-entity identifier may have zero value."


class CermUserTypeId(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )

    if mibBuilder.loadTexts:
        description = "This indicates the resource user type identifier. The resource user type identifier is used to uniquely identify a resource user type in the system."


class CermUserTypeIdOrZero(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is an extension of the CermUserTypeId convention. The latter defines a greater than zero value used to identify a resource user type in the managed system. This extension permits the additional value of zero. The value zero is object specific and must therefore be defined as part of the description of any object which uses this syntax."


class CermUserId(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This indicates the resource user identifier. The resource user identifier represents a resource user instantiated from a resource user type. This identifier is used to uniquely identify a resource user in a resource user type."


class CermUserIdOrZero(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is an extension of the CermUserId convention. The latter defines a greater than zero value used to identify a resource user in the managed system. This extension permits the additional value of zero. The value zero is object specific and must therefore be defined as part of the description of any object which uses this syntax."


class CermGroupId(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This indicates the resource group identifier. This identifier is used to uniquely identify a resource group in a resource user type."


class CermOwnerId(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This indicates the resource owner identifier. The resource owner identifier is used to uniquely identify a resource owner in the system."


class CermOwnerIdOrZero(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is an extension of the CermOwnerId convention. The latter defines a greater than zero value used to identify a resource owner in the managed system. This extension permits the additional value of zero. The value zero is object specific and must therefore be defined as part of the description of any object which uses this syntax."


class CermMonitorId(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This indicates the resource monitor identifier. The resource monitor identifier is used to uniquely identify a resource monitor in the system."


class CermUserOrGroup(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("group", 1),
          ("user", 2))
    )

    if mibBuilder.loadTexts:
        description = "This indicates one of the following: 1. group - resource group. 2. user - resource user."


class CermResUsagePct(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "This indicates the resource utilization value, in percentage. That means the percentage of resources utilized from a resource owner."


class CermThreshold(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This indicates the threshold value for resource utilization, in percentage."


class CermThresholdOrZero(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is an extension of the CermThreshold convention. The latter defines a greater than zero value used to indicate a resource utilization threshold value in percentage. This extension permits the additional value of zero. The value zero is object specific and must therefore be defined as part of the description of any object which uses this syntax."


class CermDampenInterval(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2592000),
    )

    if mibBuilder.loadTexts:
        description = "This indicates the dampening or observation interval time during which the variations in the resource utilization are not notified to any relevant resource user(s) or resource monitor(s). The interval is set to avoid unnecessary and unwanted notifications."


class CermThresholdSeverity(TextualConvention, Integer32):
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
        *(("minor", 1),
          ("major", 2),
          ("critical", 3))
    )

    if mibBuilder.loadTexts:
        description = "This indicates the severity of thresholds. The threshold severity is used to reflect the severity of resource utilization related problem in the system. There are three thresholding severity levels defined in the ERM: 1. Minor Violation of 'minor' thresholding indicates a minor problem (related to resource utilization) in the system. 2. Major Violation of 'major' thresholding indicates a major problem (related to resource utilization) in the system. 3. Critical Violation of 'critical' thresholding indicates a critical problem (related to resource utilization) in the system."


class CermNotificationSeverity(TextualConvention, Integer32):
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
        *(("none", 1),
          ("minor", 2),
          ("major", 3),
          ("critical", 4))
    )

    if mibBuilder.loadTexts:
        description = "This indicates the severity of ERM notification that reflects the severity of resource utilization related problem. The following notification severites are defined in the ERM: 1. None This indicates that the system is running without violating any applied resource utilization threshold values. 2. Minor This indicates that a 'minor' severity level threshold has been violated in the system. 3. Major This indicates that a 'major' severity level threshold has been violated in the system. 4. Critical This indicates that a 'critical' severity level threshold has been violated in the system."


class CermNotificationDirection(TextualConvention, Integer32):
    status = "current"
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

    if mibBuilder.loadTexts:
        description = "This indicates the direction/cause of the ERM notifications. There are two ERM notification directions defined in the ERM: 1. Up Notification The 'up' notification would be triggered by a resource owner when utilization of the corresponding resource exceeds an applied rising threshold value for the resource owner. The 'up' notification indicates that utilization for a resource owner has gone above an applied rising threshold. 2. Down Notification The 'down' notification would be triggered by a resource owner when resource utilization of the resource owner falls below (after exceeding an applied rising threshold value) any applied falling threshold value for the resource owner. The 'down' notification indicates that utilization for a resource owner has come down to normal state after exceeding an applied rising threshold."


# MIB Managed Objects in the order of their OIDs

_CiscoErmMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoErmMIBNotifs = _CiscoErmMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 0)
)
_CiscoErmMIBObjects_ObjectIdentity = ObjectIdentity
ciscoErmMIBObjects = _CiscoErmMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1)
)
_CermScalars_ObjectIdentity = ObjectIdentity
cermScalars = _CermScalars_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 1)
)


class _CermScalarsGlobalPolicyName_Type(SnmpAdminString):
    """Custom type cermScalarsGlobalPolicyName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CermScalarsGlobalPolicyName_Type.__name__ = "SnmpAdminString"
_CermScalarsGlobalPolicyName_Object = MibScalar
cermScalarsGlobalPolicyName = _CermScalarsGlobalPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 1, 1),
    _CermScalarsGlobalPolicyName_Type()
)
cermScalarsGlobalPolicyName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cermScalarsGlobalPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cermScalarsGlobalPolicyName.setDescription("This is a textual string containing name of the global resource policy applied in the system. If global resource policy is not applied in the system, then this scalar object will contain zero-length string. A global resource policy can be applied to the system by setting this scalar object to any global resource policy name (i.e. cermPolicyName) present in the cermConfigPolicyTable. Setting this object to zero-length string, will undo any applied global resource policy in the system.")
_CermStats_ObjectIdentity = ObjectIdentity
cermStats = _CermStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2)
)
_CermResOwnerTable_Object = MibTable
cermResOwnerTable = _CermResOwnerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cermResOwnerTable.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerTable.setDescription("This table contains information about each resource owner in the system. Each resource owner maintains a list of resource users and performs the following: a) Accounting and Thresholding Accounting and thresholding involves accounting of resources allocated to each resource user and using threshold limits for notifying resource user(s) and resource usage monitor(s) about violations. Accounting is done by each resource owner. The ERM framework allows user to configure thresholding values for each resource owner. When resource utilization of a resource owner exceeds an applied threshold value, the resource owner will send notification to relevant resource user(s). b) Notifications Sent and Actions Taken In case of system global thresholding, whenever total resource utilization of a resource owner exceeds an applied rising threshold value, the resource owner will send an 'up' notification to the ERM framework. Whenever total resource utilization of the same resource owner falls below the corresponding falling threshold value (after crossing the rising threshold value), the resource owner will sent a 'down' notification to the ERM framework. On receiving the 'up' notification, resource user(s) is(are) expected to take appropriate action by freeing the resource or limiting the resource consumption. The resource owner may restrain from allocating resource to the resource user(s) in case of the resource user(s) not taking any action.")
_CermResOwnerEntry_Object = MibTableRow
cermResOwnerEntry = _CermResOwnerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 1, 1)
)
cermResOwnerEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ERM-MIB", "cermResOwnerSubEntityId"),
    (0, "CISCO-ERM-MIB", "cermResOwnerId"),
)
if mibBuilder.loadTexts:
    cermResOwnerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerEntry.setDescription("An entry containing information about a particular resource owner. This entry includes resource owner name, measurement units for the resource owner, flag indicating whether thresholding for the resource owner is configurable by the user, number of resource users and number of resource groups for the resource owner. Whenever a resource owner registers with the ERM framework (normally this happens during system initialization), an entry for the resource owner will be included in this table. Likewise, whenever a resource owner is unregistered itself from the ERM framework, the corresponding entry in this table will be removed. Resource owners are created by the system; not by the user. The entPhysicalIndex represents the physical entity to which the resource owner belongs. Only 'module' class physical entities which run operating system with the ERM framework, are applicable here.")
_CermResOwnerSubEntityId_Type = CermSubEntityId
_CermResOwnerSubEntityId_Object = MibTableColumn
cermResOwnerSubEntityId = _CermResOwnerSubEntityId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 1, 1, 1),
    _CermResOwnerSubEntityId_Type()
)
cermResOwnerSubEntityId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermResOwnerSubEntityId.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerSubEntityId.setDescription("This object indicates the sub-entity (i.e. logical processing entity in a physical entity) in which the resource owner is present.")
_CermResOwnerId_Type = CermOwnerId
_CermResOwnerId_Object = MibTableColumn
cermResOwnerId = _CermResOwnerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 1, 1, 2),
    _CermResOwnerId_Type()
)
cermResOwnerId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermResOwnerId.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerId.setDescription("This object indicates the resource owner identifier. This object value is unique in a sub-entity.")


class _CermResOwnerName_Type(SnmpAdminString):
    """Custom type cermResOwnerName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CermResOwnerName_Type.__name__ = "SnmpAdminString"
_CermResOwnerName_Object = MibTableColumn
cermResOwnerName = _CermResOwnerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 1, 1, 3),
    _CermResOwnerName_Type()
)
cermResOwnerName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResOwnerName.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerName.setDescription("This is a textual string containing name of the resource owner. For example: cpu, memory.")


class _CermResOwnerMeasurementUnit_Type(SnmpAdminString):
    """Custom type cermResOwnerMeasurementUnit based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CermResOwnerMeasurementUnit_Type.__name__ = "SnmpAdminString"
_CermResOwnerMeasurementUnit_Object = MibTableColumn
cermResOwnerMeasurementUnit = _CermResOwnerMeasurementUnit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 1, 1, 4),
    _CermResOwnerMeasurementUnit_Type()
)
cermResOwnerMeasurementUnit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResOwnerMeasurementUnit.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerMeasurementUnit.setDescription("This is a textual string containing unit of measurement for the resource owner. For example, utilization of 'memory' and 'cpu' resource owners can be specified in terms of 'bytes' and 'percentage' respectively. In that case, this object value would be 'bytes' for the 'memory' resource owner and 'percentage' for the 'cpu' resource owner.")
_CermResOwnerThreshIsConfigurable_Type = TruthValue
_CermResOwnerThreshIsConfigurable_Object = MibTableColumn
cermResOwnerThreshIsConfigurable = _CermResOwnerThreshIsConfigurable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 1, 1, 5),
    _CermResOwnerThreshIsConfigurable_Type()
)
cermResOwnerThreshIsConfigurable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResOwnerThreshIsConfigurable.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerThreshIsConfigurable.setDescription("This is a flag indicating whether thresholding is configurable for the resource owner by users or not. Some resource owners may not allow users to configure resource utilization threshold values. This object value will be 'false' for such resource owners.")
_CermResOwnerResUserCount_Type = Unsigned32
_CermResOwnerResUserCount_Object = MibTableColumn
cermResOwnerResUserCount = _CermResOwnerResUserCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 1, 1, 6),
    _CermResOwnerResUserCount_Type()
)
cermResOwnerResUserCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResOwnerResUserCount.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerResUserCount.setDescription("This object indicates the number of resource users which consume resources from the resource owner.")
_CermResOwnerResGroupCount_Type = Unsigned32
_CermResOwnerResGroupCount_Object = MibTableColumn
cermResOwnerResGroupCount = _CermResOwnerResGroupCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 1, 1, 7),
    _CermResOwnerResGroupCount_Type()
)
cermResOwnerResGroupCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResOwnerResGroupCount.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerResGroupCount.setDescription("This object indicates the number of resource groups which consume resources from the resource owner.")
_CermResOwnerSubTypeTable_Object = MibTable
cermResOwnerSubTypeTable = _CermResOwnerSubTypeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cermResOwnerSubTypeTable.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeTable.setDescription("This table contains information about each sub-type for each resource owner in the cermResOwnerTable. For example, lets consider that the 'memory' resource owner has two sub-types called 'processor' and 'io' in the system. Then, two entries (one is for 'processor' memory and another one is for 'io' memory) will be present in this table for the 'memory' resource owner. If a resource owner does not have any sub-types, then this table will have an entry with the zero value for the cermResOwnerSubTypeId and zero-length string value for the cermResOwnerSubTypeName, for the corresponding resource owner.")
_CermResOwnerSubTypeEntry_Object = MibTableRow
cermResOwnerSubTypeEntry = _CermResOwnerSubTypeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 2, 1)
)
cermResOwnerSubTypeEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ERM-MIB", "cermResOwnerSubEntityId"),
    (0, "CISCO-ERM-MIB", "cermResOwnerId"),
    (0, "CISCO-ERM-MIB", "cermResOwnerSubTypeId"),
)
if mibBuilder.loadTexts:
    cermResOwnerSubTypeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeEntry.setDescription("An entry containing information about a resource owner sub-type. This entry includes resource owner sub-type name, utilization in percentage, utilization in its own measurement unit, maximum utilization in its own measurement unit and current global notification severity level for the resource owner sub-type. Whenever a resource owner is registered with the ERM framework (normally this happens during system initialization), a new entry will be included in the cermResOwnerTable for the resource owner. At the sametime, one new entry will be included in this table for each sub-type of the resource owner. Likewise, whenever a resource owner is unregistered from the ERM framework, the resource owner entry will be removed from the cermResOwnerTable and the corresponding resource owner sub-types entries will be removed from this table. The entPhysicalIndex represents the physical entity to which the resource owner belongs. Only 'module' class physical entities which run operating system with the ERM framework, are applicable here.")
_CermResOwnerSubTypeId_Type = Unsigned32
_CermResOwnerSubTypeId_Object = MibTableColumn
cermResOwnerSubTypeId = _CermResOwnerSubTypeId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 2, 1, 1),
    _CermResOwnerSubTypeId_Type()
)
cermResOwnerSubTypeId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeId.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeId.setDescription("This object indicates the resource owner sub-type identifier. If the resource owner does not have any sub-types, this object value for the resource owner will be zero. Otherwise, it will have a non-zero value.")


class _CermResOwnerSubTypeName_Type(SnmpAdminString):
    """Custom type cermResOwnerSubTypeName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CermResOwnerSubTypeName_Type.__name__ = "SnmpAdminString"
_CermResOwnerSubTypeName_Object = MibTableColumn
cermResOwnerSubTypeName = _CermResOwnerSubTypeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 2, 1, 2),
    _CermResOwnerSubTypeName_Type()
)
cermResOwnerSubTypeName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeName.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeName.setDescription("This is a textual string indicating name of the resource owner sub-type. For example, 'processor' memory and 'io' memory are two sub-types in the 'memory' resource owner. If the resource owner does not have any sub-types, this object value for the resource owner will be a zero-length string.")
_CermResOwnerSubTypeUsagePct_Type = CermResUsagePct
_CermResOwnerSubTypeUsagePct_Object = MibTableColumn
cermResOwnerSubTypeUsagePct = _CermResOwnerSubTypeUsagePct_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 2, 1, 3),
    _CermResOwnerSubTypeUsagePct_Type()
)
cermResOwnerSubTypeUsagePct.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeUsagePct.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeUsagePct.setUnits("percentage")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeUsagePct.setDescription("This object indicates the percentage of resource utilized for the resource owner sub-type.")
_CermResOwnerSubTypeUsage_Type = Unsigned32
_CermResOwnerSubTypeUsage_Object = MibTableColumn
cermResOwnerSubTypeUsage = _CermResOwnerSubTypeUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 2, 1, 4),
    _CermResOwnerSubTypeUsage_Type()
)
cermResOwnerSubTypeUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeUsage.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeUsage.setDescription("This object indicates the resource utilization, in the unit of measurement specified by the object cermResOwnerMeasurementUnit, for the corresponding resource owner sub-type.")
_CermResOwnerSubTypeMaxUsage_Type = Unsigned32
_CermResOwnerSubTypeMaxUsage_Object = MibTableColumn
cermResOwnerSubTypeMaxUsage = _CermResOwnerSubTypeMaxUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 2, 1, 5),
    _CermResOwnerSubTypeMaxUsage_Type()
)
cermResOwnerSubTypeMaxUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeMaxUsage.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeMaxUsage.setDescription("This object indicates the maximum resource utilization since the system has been up, in the measurement unit specified by the object cermResOwnerMeasurementUnit, for the corresponding resource owner sub-type. For example, if maximum utilization for the 'io' memory resource owner is 15000000 bytes since the system has been up, this object value for the 'io' memory resource owner would be 15000000. If this object is not implemented for the resource owner sub-type, then value of this object would be zero.")
_CermResOwnerSubTypeGlobNotifSeverity_Type = CermNotificationSeverity
_CermResOwnerSubTypeGlobNotifSeverity_Object = MibTableColumn
cermResOwnerSubTypeGlobNotifSeverity = _CermResOwnerSubTypeGlobNotifSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 2, 1, 6),
    _CermResOwnerSubTypeGlobNotifSeverity_Type()
)
cermResOwnerSubTypeGlobNotifSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeGlobNotifSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeGlobNotifSeverity.setDescription("This object indicates the current global notification severity level for the resource owner sub-type.")
_CermResOwnerSubTypeThresholdTable_Object = MibTable
cermResOwnerSubTypeThresholdTable = _CermResOwnerSubTypeThresholdTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cermResOwnerSubTypeThresholdTable.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeThresholdTable.setDescription("This table contains information about each applied global threshold configuration for each resource owner sub-type in the system.")
_CermResOwnerSubTypeThresholdEntry_Object = MibTableRow
cermResOwnerSubTypeThresholdEntry = _CermResOwnerSubTypeThresholdEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 3, 1)
)
cermResOwnerSubTypeThresholdEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ERM-MIB", "cermResOwnerSubEntityId"),
    (0, "CISCO-ERM-MIB", "cermResOwnerId"),
    (0, "CISCO-ERM-MIB", "cermResOwnerSubTypeId"),
    (0, "CISCO-ERM-MIB", "cermResOwnerSubTypeThreshSeverity"),
)
if mibBuilder.loadTexts:
    cermResOwnerSubTypeThresholdEntry.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeThresholdEntry.setDescription("An entry containing an applied global threshold configuration details for a resource owner sub-type. This entry includes threshold severity level, rising threshold value, rising interval time, falling threshold value and falling interval time for the threshold configuration. One or more entries will be included in this table when a global resource policy is applied. If the system has internally applied any threshold values, those threshold configurations will also be present in this table. For example, if the applied global resource policy has 'major' and 'critical' severity threshold configurations for 'processor' memory sub-type of the 'memory' resource owner, then two entries will be included in this table for the 'processor' memory sub-type. All threshold configuration entries included via applying the global resource policy, will be removed when the applied global resource policy is unapplied/unconfigured. Note: Global resource policy is applied by setting the scalar object cermScalarsGlobalPolicyName to an existing global resource policy in the cermConfigPolicyTable. Global resource policy is unapplied by setting the cermScalarsGlobalPolicyName to zero-length string. Apart from threshold configurations in the applied global resource policy (those are configured and applied by the user), the system may have some internally applied global threshold configurations for some resource owners for which the user is not allowed to configure thresholding. The entPhysicalIndex represents the physical entity to which the resource owner belongs. Only 'module' class physical entities which run operating system with the ERM framework, are applicable here.")
_CermResOwnerSubTypeThreshSeverity_Type = CermThresholdSeverity
_CermResOwnerSubTypeThreshSeverity_Object = MibTableColumn
cermResOwnerSubTypeThreshSeverity = _CermResOwnerSubTypeThreshSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 3, 1, 1),
    _CermResOwnerSubTypeThreshSeverity_Type()
)
cermResOwnerSubTypeThreshSeverity.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeThreshSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeThreshSeverity.setDescription("This object identifies the threshold severity of an applied threshold configuration, for a resource owner sub-type.")
_CermResOwnerSubTypeRisingThresh_Type = CermThreshold
_CermResOwnerSubTypeRisingThresh_Object = MibTableColumn
cermResOwnerSubTypeRisingThresh = _CermResOwnerSubTypeRisingThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 3, 1, 2),
    _CermResOwnerSubTypeRisingThresh_Type()
)
cermResOwnerSubTypeRisingThresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeRisingThresh.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeRisingThresh.setDescription("This object indicates the applied global rising threshold value for the resource owner sub-type. When total resource utilization of the resource owner sub-type exceeds the rising threshold value set for it, the resource owner sends an 'up' notification to the ERM framework. If the ERM framework did not receive any 'down' notification from the same resource owner sub-type till the rising interval time (represented by cermResOwnerSubTypeRisingInterval) is elapsed, the 'up' notification will be sent to all resource users which consume resources from the resource owner. The order of sending the 'up' notification will be based on priority of those resource users. Lowest priority resource user will get the 'up' notification first. Upon receiving the 'up' notification, the resource users can take appropriate action (for example, limiting consumption of the concerned resource).")
_CermResOwnerSubTypeRisingInterval_Type = CermDampenInterval
_CermResOwnerSubTypeRisingInterval_Object = MibTableColumn
cermResOwnerSubTypeRisingInterval = _CermResOwnerSubTypeRisingInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 3, 1, 3),
    _CermResOwnerSubTypeRisingInterval_Type()
)
cermResOwnerSubTypeRisingInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeRisingInterval.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeRisingInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeRisingInterval.setDescription("This object indicates the dampening interval time for the global rising threshold, specified in the applied threshold configuration for the resource owner sub-type. Whenever the ERM framework gets an 'up' notification from the resource owner sub-type, it will wait till the rising interval time (represented by this object) is elapsed. If the ERM framework did not receive any 'down' notification from the same resource owner sub-type before the rising interval time is elapsed, it will send the 'up' notification to all resource users which consume resources from the resource owner. Otherwise, the 'up' notification will be dropped by the ERM framework. If the global rising threshold is configured but the rising interval time is not configured in the applied threshold configuration for the resource owner sub-type, then default value would be taken. The default value is specific to the resource owner sub-type.")
_CermResOwnerSubTypeFallingThresh_Type = CermThreshold
_CermResOwnerSubTypeFallingThresh_Object = MibTableColumn
cermResOwnerSubTypeFallingThresh = _CermResOwnerSubTypeFallingThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 3, 1, 4),
    _CermResOwnerSubTypeFallingThresh_Type()
)
cermResOwnerSubTypeFallingThresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeFallingThresh.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeFallingThresh.setDescription("This object indicates the applied global falling threshold value for the resource owner sub-type. The global falling threshold value will be applicable only after an 'up' notification is sent by the resource owner. When resource utilization of the resource owner sub-type falls below the applied global falling threshold value (after crossing the corresponding global rising threshold value), the resource owner sub-type sends a 'down' notification to the ERM framework. If the ERM framework did not receive any 'up' notification from the same resource owner sub-type till the falling interval time (represented by the object cermResOwnerSubTypeFallingInterval) is elapsed, the 'down' notification will be sent to all resource users which consume resources from the concerned resource owner sub-type. The order of sending the 'down' notification will be based on priority of those resource users. Highest priority resource user will get the 'down' notification first. Upon receiving the 'down' notification, the resource users can start consuming the concerned resource as usual. If the global rising threshold value is configured but the global falling threshold value is not configured in the applied threshold configuration for the resource owner sub-type, then default value would be taken. The default value is specific to the resource owner sub-type and may depend on the rising threshold value.")
_CermResOwnerSubTypeFallingInterval_Type = CermDampenInterval
_CermResOwnerSubTypeFallingInterval_Object = MibTableColumn
cermResOwnerSubTypeFallingInterval = _CermResOwnerSubTypeFallingInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 3, 1, 5),
    _CermResOwnerSubTypeFallingInterval_Type()
)
cermResOwnerSubTypeFallingInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeFallingInterval.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeFallingInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cermResOwnerSubTypeFallingInterval.setDescription("This object indicates the dampening interval time for the global falling threshold, specified in the applied threshold configuration for the resource owner sub-type. Whenever the ERM framework gets a 'down' notification from the resource owner sub-type, it will wait till the falling interval time (represented by this object) is elapsed. If the ERM framework did not receive any 'up' notification from the same resource owner sub-type before the falling interval time is elapsed, it will send the 'down' notification to all resource users which consume resources from the concerned resource owner sub-type. Otherwise, the 'down' notification will be dropped by the ERM framework. If the global rising threshold is configured but the falling interval time is not configured in the applied threshold configuration for the resource owner sub-type, then default value would be taken. The default value is specific to the resource owner sub-type.")
_CermResUserTypeTable_Object = MibTable
cermResUserTypeTable = _CermResUserTypeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 4)
)
if mibBuilder.loadTexts:
    cermResUserTypeTable.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserTypeTable.setDescription("This table contains information about each resource user type in the system. This table will have one entry for each resource user type in the system.")
_CermResUserTypeEntry_Object = MibTableRow
cermResUserTypeEntry = _CermResUserTypeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 4, 1)
)
cermResUserTypeEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ERM-MIB", "cermResUserTypeSubEntityId"),
    (0, "CISCO-ERM-MIB", "cermResUserTypeId"),
)
if mibBuilder.loadTexts:
    cermResUserTypeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserTypeEntry.setDescription("An entry containing information about a particular resource user type in the system. This entry includes the resource user type name, number of resource owners present in the resource user type, number of resource users and resource groups instantiated from the resource user type. Whenever a new resource user type is registered with the ERM framework (normally this happens during system initialization), an entry will be included in this table for the resource user type. Likewise, whenever a resource user type is unregistered from the ERM framework, the corresponding resource user type entry in this table will be removed. The entPhysicalIndex represents the physical entity to which the resource user type belongs. Only 'module' class physical entities which run operating system with the ERM framework, are applicable here.")
_CermResUserTypeSubEntityId_Type = CermSubEntityId
_CermResUserTypeSubEntityId_Object = MibTableColumn
cermResUserTypeSubEntityId = _CermResUserTypeSubEntityId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 4, 1, 1),
    _CermResUserTypeSubEntityId_Type()
)
cermResUserTypeSubEntityId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermResUserTypeSubEntityId.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserTypeSubEntityId.setDescription("This object indicates the sub-entity (i.e. logical processing entity in a physical entity) in which the resource user type is present.")
_CermResUserTypeId_Type = CermUserTypeId
_CermResUserTypeId_Object = MibTableColumn
cermResUserTypeId = _CermResUserTypeId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 4, 1, 2),
    _CermResUserTypeId_Type()
)
cermResUserTypeId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermResUserTypeId.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserTypeId.setDescription("This object indicates the resource user type identifier. This uniquely identifies a resource user type in a sub-entity.")


class _CermResUserTypeName_Type(SnmpAdminString):
    """Custom type cermResUserTypeName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CermResUserTypeName_Type.__name__ = "SnmpAdminString"
_CermResUserTypeName_Object = MibTableColumn
cermResUserTypeName = _CermResUserTypeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 4, 1, 3),
    _CermResUserTypeName_Type()
)
cermResUserTypeName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResUserTypeName.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserTypeName.setDescription("This is a textual string containing name of the resource user type.")
_CermResUserTypeResOwnerCount_Type = Unsigned32
_CermResUserTypeResOwnerCount_Object = MibTableColumn
cermResUserTypeResOwnerCount = _CermResUserTypeResOwnerCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 4, 1, 4),
    _CermResUserTypeResOwnerCount_Type()
)
cermResUserTypeResOwnerCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResUserTypeResOwnerCount.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserTypeResOwnerCount.setDescription("This object indicates the number of resource owners in the resource user type.")
_CermResUserTypeResUserCount_Type = Unsigned32
_CermResUserTypeResUserCount_Object = MibTableColumn
cermResUserTypeResUserCount = _CermResUserTypeResUserCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 4, 1, 5),
    _CermResUserTypeResUserCount_Type()
)
cermResUserTypeResUserCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResUserTypeResUserCount.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserTypeResUserCount.setDescription("This object indicates the number of resource users instantiated from the resource user type. This object value will be equal to the number of resource user entries present in the cermResUserTable for the resource user type.")
_CermResUserTypeResGroupCount_Type = Unsigned32
_CermResUserTypeResGroupCount_Object = MibTableColumn
cermResUserTypeResGroupCount = _CermResUserTypeResGroupCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 4, 1, 6),
    _CermResUserTypeResGroupCount_Type()
)
cermResUserTypeResGroupCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResUserTypeResGroupCount.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserTypeResGroupCount.setDescription("This object indicates the number of resource groups in the resource user type. This object value will be equal to the number of resource group entries present in the cermResGroupTable for the resource user type.")
_CermResUserTable_Object = MibTable
cermResUserTable = _CermResUserTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 5)
)
if mibBuilder.loadTexts:
    cermResUserTable.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserTable.setDescription("A table which contains information about each resource user in the system. This table will have one entry for each resource user in the system.")
_CermResUserEntry_Object = MibTableRow
cermResUserEntry = _CermResUserEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 5, 1)
)
cermResUserEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ERM-MIB", "cermResUserTypeSubEntityId"),
    (0, "CISCO-ERM-MIB", "cermResUserTypeId"),
    (0, "CISCO-ERM-MIB", "cermResUserId"),
)
if mibBuilder.loadTexts:
    cermResUserEntry.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserEntry.setDescription("An entry containing information about a particular resource user in the system. This entry includes the resource user name and priority of the resource user. Whenever a new resource user is registered with the ERM framework (normally this happens when the resource user is created in the system), an entry will be included in this table for the resource user. Likewise, whenever a resource user is unregistered from the ERM framework, the corresponding resource user entry in this table will be removed. The entPhysicalIndex represents the physical entity to which the resource user belongs. Only 'module' class physical entities which run operating system with the ERM framework, are applicable here.")
_CermResUserId_Type = CermUserId
_CermResUserId_Object = MibTableColumn
cermResUserId = _CermResUserId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 5, 1, 1),
    _CermResUserId_Type()
)
cermResUserId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermResUserId.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserId.setDescription("This object indicates the resource user identifier. This uniquely identifies a resource user in a resource user type.")


class _CermResUserName_Type(SnmpAdminString):
    """Custom type cermResUserName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CermResUserName_Type.__name__ = "SnmpAdminString"
_CermResUserName_Object = MibTableColumn
cermResUserName = _CermResUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 5, 1, 2),
    _CermResUserName_Type()
)
cermResUserName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResUserName.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserName.setDescription("This object is a textual string containing name of the resource user. For example: 'IP Input' process.")
_CermResUserPriority_Type = Unsigned32
_CermResUserPriority_Object = MibTableColumn
cermResUserPriority = _CermResUserPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 5, 1, 3),
    _CermResUserPriority_Type()
)
cermResUserPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResUserPriority.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserPriority.setDescription("This object indicates priority of the resource user. High value for this object indicates that corresponding resource user has *low* priority and vice versa. The global ERM notification will be sent to the resource user in the order based on its priority. Lowest priority resource user (i.e. resource user which has highest value for this object) will get the global 'up' notification first and 'down' notification last.")
_CermResUserResGroupId_Type = CermGroupId
_CermResUserResGroupId_Object = MibTableColumn
cermResUserResGroupId = _CermResUserResGroupId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 5, 1, 4),
    _CermResUserResGroupId_Type()
)
cermResUserResGroupId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResUserResGroupId.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserResGroupId.setDescription("This object indicates the resource group in which the resource user is present. If the resource user does not belong to any resource group, then the value of this object will be zero. Otherwise, this object will contain value of the object cermResGroupId corresponding to the resource group entry in the cermResGroupTable.")
_CermResGroupTable_Object = MibTable
cermResGroupTable = _CermResGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 6)
)
if mibBuilder.loadTexts:
    cermResGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cermResGroupTable.setDescription("This table contains information about each resource group in the system. This table will have one entry for each resource group in the system.")
_CermResGroupEntry_Object = MibTableRow
cermResGroupEntry = _CermResGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 6, 1)
)
cermResGroupEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ERM-MIB", "cermResUserTypeSubEntityId"),
    (0, "CISCO-ERM-MIB", "cermResUserTypeId"),
    (0, "CISCO-ERM-MIB", "cermResGroupId"),
)
if mibBuilder.loadTexts:
    cermResGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cermResGroupEntry.setDescription("An entry containing information about a particular resource group in the system. This entry includes the resource group name and number of resource users in the resource group. Whenever a new resource group is configured, an entry will be included in this table for the resource group. Likewise, whenever a resource group is unconfigured, the corresponding resource group entry in this table will be removed. Resource groups can be created/deleted by the user using the table cermConfigResGroupTable. Resource groups will also be created internally if multiple instances of same resource user (i.e. more than one resource users with the same name) are present in the system. The entPhysicalIndex represents the physical entity to which the resource group belongs. Only 'module' class physical entities which run operating system with the ERM framework, are applicable here.")
_CermResGroupId_Type = CermGroupId
_CermResGroupId_Object = MibTableColumn
cermResGroupId = _CermResGroupId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 6, 1, 1),
    _CermResGroupId_Type()
)
cermResGroupId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermResGroupId.setStatus("current")
if mibBuilder.loadTexts:
    cermResGroupId.setDescription("This object indicates the resource group identifier. This uniquely identifies a resource group in a resource user type.")


class _CermResGroupName_Type(SnmpAdminString):
    """Custom type cermResGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CermResGroupName_Type.__name__ = "SnmpAdminString"
_CermResGroupName_Object = MibTableColumn
cermResGroupName = _CermResGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 6, 1, 2),
    _CermResGroupName_Type()
)
cermResGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cermResGroupName.setDescription("This object is a textual string containing name of the resource group. If the resource group has been configured by the user, this object will contain value of the cermConfigResGroupName corresponding to the configured resource group in the cermConfigResGroupTable.")
_CermResGroupUserInstanceCount_Type = Unsigned32
_CermResGroupUserInstanceCount_Object = MibTableColumn
cermResGroupUserInstanceCount = _CermResGroupUserInstanceCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 6, 1, 3),
    _CermResGroupUserInstanceCount_Type()
)
cermResGroupUserInstanceCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResGroupUserInstanceCount.setStatus("current")
if mibBuilder.loadTexts:
    cermResGroupUserInstanceCount.setDescription("This object indicates the number of resource user instances present in the resource group.")
_CermResGroupResUserTable_Object = MibTable
cermResGroupResUserTable = _CermResGroupResUserTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 7)
)
if mibBuilder.loadTexts:
    cermResGroupResUserTable.setStatus("current")
if mibBuilder.loadTexts:
    cermResGroupResUserTable.setDescription("This table has list of resource users present in each resource group.")
_CermResGroupResUserEntry_Object = MibTableRow
cermResGroupResUserEntry = _CermResGroupResUserEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 7, 1)
)
cermResGroupResUserEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ERM-MIB", "cermResUserTypeSubEntityId"),
    (0, "CISCO-ERM-MIB", "cermResUserTypeId"),
    (0, "CISCO-ERM-MIB", "cermResGroupId"),
    (0, "CISCO-ERM-MIB", "cermResGroupResUserId"),
)
if mibBuilder.loadTexts:
    cermResGroupResUserEntry.setStatus("current")
if mibBuilder.loadTexts:
    cermResGroupResUserEntry.setDescription("An entry containing a resource group identifier and one of the resource users identifier in the resource group. Whenever a new resource user is added into a resource group, an entry will be included in this table. Likewise, whenever a resource user is removed from a resource group, the corresponding entry in this table will be removed. The entPhysicalIndex represents the physical entity to which the resource group and resource user belong. Only 'module' class physical entities which run operating system with the ERM framework, are applicable here.")
_CermResGroupResUserId_Type = CermUserId
_CermResGroupResUserId_Object = MibTableColumn
cermResGroupResUserId = _CermResGroupResUserId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 7, 1, 1),
    _CermResGroupResUserId_Type()
)
cermResGroupResUserId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResGroupResUserId.setStatus("current")
if mibBuilder.loadTexts:
    cermResGroupResUserId.setDescription("This object identifies one of the resource users in a particular resource group. This object will contain value of the cermResUserId, in the cermResUserTable, corresponding to one of resource users in the resource group.")
_CermResOwnerResUserOrGroupTable_Object = MibTable
cermResOwnerResUserOrGroupTable = _CermResOwnerResUserOrGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 8)
)
if mibBuilder.loadTexts:
    cermResOwnerResUserOrGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerResUserOrGroupTable.setDescription("This table contains information about each resource owner sub-type and resource user/group relationship.")
_CermResOwnerResUserOrGroupEntry_Object = MibTableRow
cermResOwnerResUserOrGroupEntry = _CermResOwnerResUserOrGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 8, 1)
)
cermResOwnerResUserOrGroupEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ERM-MIB", "cermResOwnerSubEntityId"),
    (0, "CISCO-ERM-MIB", "cermResOwnerId"),
    (0, "CISCO-ERM-MIB", "cermResOwnerSubTypeId"),
    (0, "CISCO-ERM-MIB", "cermResOwnerResUserTypeId"),
    (0, "CISCO-ERM-MIB", "cermResOwnerResUserOrGroupId"),
)
if mibBuilder.loadTexts:
    cermResOwnerResUserOrGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerResUserOrGroupEntry.setDescription("An entry containing information about a resource owner sub-type and resource user/group relationship. Whenever a resource user/group is registered with the ERM framework, one or more number of entries will be created in this table. The number of entries that will be created, depends upon the number of resource owners in the resource user type from which the resource user was instantiated and the number of sub-types in each resource owner. Even if the resource owner does not have any sub-types, there will be one entry per resource user/group for the resource owner. The entPhysicalIndex represents the physical entity to which the resource owner and resource user belong. Only 'module' class physical entities which run operating system with the ERM framework, are applicable here.")
_CermResOwnerResUserTypeId_Type = CermUserTypeId
_CermResOwnerResUserTypeId_Object = MibTableColumn
cermResOwnerResUserTypeId = _CermResOwnerResUserTypeId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 8, 1, 1),
    _CermResOwnerResUserTypeId_Type()
)
cermResOwnerResUserTypeId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermResOwnerResUserTypeId.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerResUserTypeId.setDescription("This object identifies the resource user type corresponding to the resource user/group which is part of the resource owner <-> resource user/group relationship. This object will contain value of the cermResUserTypeId in the cermResUserTypeTable, corresponding to the resource user type.")
_CermResOwnerResUserOrGroupId_Type = CermUserId
_CermResOwnerResUserOrGroupId_Object = MibTableColumn
cermResOwnerResUserOrGroupId = _CermResOwnerResUserOrGroupId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 8, 1, 2),
    _CermResOwnerResUserOrGroupId_Type()
)
cermResOwnerResUserOrGroupId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermResOwnerResUserOrGroupId.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerResUserOrGroupId.setDescription("This object identifies the resource group/user which is part of the resource owner sub-type <-> resource group/user relationship. If the cermResUserOrGroupFlag is 'user', this object will contain value of the cermResUserId for one of the resource user entry in the cermResUserTable. If the cermResUserOrGroupFlag is 'group', this object will contain value of the cermResGroupId for one of the resource group entry in the cermResGroupTable.")
_CermResUserOrGroupFlag_Type = CermUserOrGroup
_CermResUserOrGroupFlag_Object = MibTableColumn
cermResUserOrGroupFlag = _CermResUserOrGroupFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 8, 1, 3),
    _CermResUserOrGroupFlag_Type()
)
cermResUserOrGroupFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResUserOrGroupFlag.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserOrGroupFlag.setDescription("This is a flag indicating whether corresponding entry belongs to a resource group or resource user. If this object value is 'user', this entry belongs to a resource owner sub-type <-> resource user relationship. If this object value is 'group', this entry belongs to a resource owner sub-type <-> resource group relationship.")
_CermResUserOrGroupUsagePct_Type = CermResUsagePct
_CermResUserOrGroupUsagePct_Object = MibTableColumn
cermResUserOrGroupUsagePct = _CermResUserOrGroupUsagePct_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 8, 1, 4),
    _CermResUserOrGroupUsagePct_Type()
)
cermResUserOrGroupUsagePct.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResUserOrGroupUsagePct.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserOrGroupUsagePct.setUnits("percentage")
if mibBuilder.loadTexts:
    cermResUserOrGroupUsagePct.setDescription("This object indicates percentage of resources utilized from the resource owner sub-type by the resource user (if the cermResUserOrGroupFlag is 'user') or resource group (if the cermResUserOrGroupFlag is 'group'). For example, if 1 MB out of 50 MB 'processor' memory has been utilized by the resource user 'RU-1', then value of this object would be 2 in the entry corresponding to the 'processor' memory <-> 'RU-1' relationship.")
_CermResUserOrGroupUsage_Type = Unsigned32
_CermResUserOrGroupUsage_Object = MibTableColumn
cermResUserOrGroupUsage = _CermResUserOrGroupUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 8, 1, 5),
    _CermResUserOrGroupUsage_Type()
)
cermResUserOrGroupUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResUserOrGroupUsage.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserOrGroupUsage.setDescription("This object indicates the amount of resources utilized from the resource owner sub-type by the resource user (if the cermResUserOrGroupFlag is 'user') or resource group (if the cermResUserOrGroupFlag is 'group'), in the unit of measurement indicated by the object cermResOwnerMeasurementUnit for the corresponding resource owner. For example, if 1 MB (i.e. 1048576 bytes) of 'processor' memory has been utilized by the resource user 'RU-1', then value of this object would be 1048576 in the entry corresponding to the 'processor' memory <-> 'RU-1' relationship.")
_CermResUserOrGroupMaxUsage_Type = Unsigned32
_CermResUserOrGroupMaxUsage_Object = MibTableColumn
cermResUserOrGroupMaxUsage = _CermResUserOrGroupMaxUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 8, 1, 6),
    _CermResUserOrGroupMaxUsage_Type()
)
cermResUserOrGroupMaxUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResUserOrGroupMaxUsage.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserOrGroupMaxUsage.setDescription("This object indicates the maximum amount of resource utilized from the resource owner sub-type by the resource user (if the cermResUserOrGroupFlag is 'user') or resource group (if the cermResUserOrGroupFlag is 'group') since the system has been up, in the unit of measurement specified by the object cermResOwnerMeasurementUnit for the corresponding resource owner. If this object is not implemented by the resource owner sub-type, then value of this object would be zero.")
_CermResUserOrGroupNotifSeverity_Type = CermNotificationSeverity
_CermResUserOrGroupNotifSeverity_Object = MibTableColumn
cermResUserOrGroupNotifSeverity = _CermResUserOrGroupNotifSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 8, 1, 7),
    _CermResUserOrGroupNotifSeverity_Type()
)
cermResUserOrGroupNotifSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResUserOrGroupNotifSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserOrGroupNotifSeverity.setDescription("This object indicates the user local current notification severity for the resource owner sub-type and resource user/group relationship. For example, lets assume that the resource user 'RU-1' has utilized the 'processor' memory more than the applied *minor* severity user local rising threshold value (and its utilization is still above the corresponding falling threshold value), then current user local notification severity for the 'processor' memory <-> 'RU-1' relationship would be 'minor'.")
_CermResUserOrGroupGlobNotifSeverity_Type = CermNotificationSeverity
_CermResUserOrGroupGlobNotifSeverity_Object = MibTableColumn
cermResUserOrGroupGlobNotifSeverity = _CermResUserOrGroupGlobNotifSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 8, 1, 8),
    _CermResUserOrGroupGlobNotifSeverity_Type()
)
cermResUserOrGroupGlobNotifSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResUserOrGroupGlobNotifSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserOrGroupGlobNotifSeverity.setDescription("This object indicates per user global current notification severity for the resource owner sub-type and resource user/group relationship. For example, lets assume that total utilization of the 'processor' memory resource owner has exceeded the applied per user global rising threshold value for *minor* severity (and its utilization is still above the corresponding falling threshold value), then current per user global notification severity for the 'processor' memory and 'RU-1' relationship would be 'minor'.")
_CermResOwnerResUserOrGroupThresholdTable_Object = MibTable
cermResOwnerResUserOrGroupThresholdTable = _CermResOwnerResUserOrGroupThresholdTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 9)
)
if mibBuilder.loadTexts:
    cermResOwnerResUserOrGroupThresholdTable.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerResUserOrGroupThresholdTable.setDescription("This table contains information about each applied threshold configuration for each resource owner sub-type <-> resource user/group relationship. This table will have an entry for each threshold configuration for each resource owner sub-type <-> resource user/group relationship for which a rising threshold value is set. If rising threshold value is not set for a resource owner sub-type <-> resource user/group relationship, then an entry will not be present in this table for the relationship.")
_CermResOwnerResUserOrGroupThresholdEntry_Object = MibTableRow
cermResOwnerResUserOrGroupThresholdEntry = _CermResOwnerResUserOrGroupThresholdEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 9, 1)
)
cermResOwnerResUserOrGroupThresholdEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ERM-MIB", "cermResOwnerSubEntityId"),
    (0, "CISCO-ERM-MIB", "cermResOwnerId"),
    (0, "CISCO-ERM-MIB", "cermResOwnerSubTypeId"),
    (0, "CISCO-ERM-MIB", "cermResOwnerResUserTypeId"),
    (0, "CISCO-ERM-MIB", "cermResOwnerResUserOrGroupId"),
    (0, "CISCO-ERM-MIB", "cermResUserOrGroupThreshIsUserGlob"),
    (0, "CISCO-ERM-MIB", "cermResUserOrGroupThreshSeverity"),
)
if mibBuilder.loadTexts:
    cermResOwnerResUserOrGroupThresholdEntry.setStatus("current")
if mibBuilder.loadTexts:
    cermResOwnerResUserOrGroupThresholdEntry.setDescription("An entry containing information about a applied threshold configuration for a resource owner sub-type <-> resource user/group relationship. Whenever a local resource policy is applied for a resource user/group, one or more number of entries will be included in this table. The number of entries that will be created, depends upon the number of threshold configurations present in the local resource policy. The entPhysicalIndex represents the physical entity to which the resource owner and resource user belong. Only 'module' class physical entities which run operating system with the ERM framework, are applicable here.")
_CermResUserOrGroupThreshIsUserGlob_Type = TruthValue
_CermResUserOrGroupThreshIsUserGlob_Object = MibTableColumn
cermResUserOrGroupThreshIsUserGlob = _CermResUserOrGroupThreshIsUserGlob_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 9, 1, 1),
    _CermResUserOrGroupThreshIsUserGlob_Type()
)
cermResUserOrGroupThreshIsUserGlob.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermResUserOrGroupThreshIsUserGlob.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserOrGroupThreshIsUserGlob.setDescription("A flag which indicates whether the threshold configuration is about user local thresholding or per user global thresholding. The value of this object would be 'true' for the per user global threshold configuration.")
_CermResUserOrGroupThreshSeverity_Type = CermThresholdSeverity
_CermResUserOrGroupThreshSeverity_Object = MibTableColumn
cermResUserOrGroupThreshSeverity = _CermResUserOrGroupThreshSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 9, 1, 2),
    _CermResUserOrGroupThreshSeverity_Type()
)
cermResUserOrGroupThreshSeverity.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermResUserOrGroupThreshSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserOrGroupThreshSeverity.setDescription("This object indicates the threshold severity for the threshold configuration entry. The value of this object can be 'minor', 'major' and 'critical'.")
_CermResUserOrGroupThreshFlag_Type = CermUserOrGroup
_CermResUserOrGroupThreshFlag_Object = MibTableColumn
cermResUserOrGroupThreshFlag = _CermResUserOrGroupThreshFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 9, 1, 3),
    _CermResUserOrGroupThreshFlag_Type()
)
cermResUserOrGroupThreshFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResUserOrGroupThreshFlag.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserOrGroupThreshFlag.setDescription("This is a flag indicating whether corresponding entry belongs to a resource group or resource user. If this object value is 'user', this entry belongs to a resource owner sub-type <-> resource user relationship. If this object value is 'group', this entry belongs to a resource owner sub-type <-> resource group relationship.")
_CermResUserOrGroupRisingThresh_Type = CermThreshold
_CermResUserOrGroupRisingThresh_Object = MibTableColumn
cermResUserOrGroupRisingThresh = _CermResUserOrGroupRisingThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 9, 1, 4),
    _CermResUserOrGroupRisingThresh_Type()
)
cermResUserOrGroupRisingThresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResUserOrGroupRisingThresh.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserOrGroupRisingThresh.setDescription("This object indicates the rising threshold value set for the thereshold configuration for the resource owner sub-type <-> resource user/group relationship. If the rising threshold value is not set for the resource owner sub-type <-> resource user/group relationship, then this table will not have any entry for the relationship.")
_CermResUserOrGroupRisingInterval_Type = CermDampenInterval
_CermResUserOrGroupRisingInterval_Object = MibTableColumn
cermResUserOrGroupRisingInterval = _CermResUserOrGroupRisingInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 9, 1, 5),
    _CermResUserOrGroupRisingInterval_Type()
)
cermResUserOrGroupRisingInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResUserOrGroupRisingInterval.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserOrGroupRisingInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cermResUserOrGroupRisingInterval.setDescription("This object indicates dampening interval time set for the rising threshold for the threshold configuration entry in this table. If the rising threshold value is configured but the rising interval time is not configured for the resource owner sub-type <-> resource user/group relationship, then default value would be taken. The default value is specific to the resource owner sub-type.")
_CermResUserOrGroupFallingThresh_Type = CermThreshold
_CermResUserOrGroupFallingThresh_Object = MibTableColumn
cermResUserOrGroupFallingThresh = _CermResUserOrGroupFallingThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 9, 1, 6),
    _CermResUserOrGroupFallingThresh_Type()
)
cermResUserOrGroupFallingThresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResUserOrGroupFallingThresh.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserOrGroupFallingThresh.setDescription("This object indicates the falling threshold value set for the threshold configuration for the resource owner sub-type <-> resource user/group relationship. If the rising threshold value is configured but the falling threshold value is not configured for the resource owner sub-type <-> resource user/group relationship, then default value would be taken. The default value is specific to the resource owner sub-type.")
_CermResUserOrGroupFallingInterval_Type = CermDampenInterval
_CermResUserOrGroupFallingInterval_Object = MibTableColumn
cermResUserOrGroupFallingInterval = _CermResUserOrGroupFallingInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 9, 1, 7),
    _CermResUserOrGroupFallingInterval_Type()
)
cermResUserOrGroupFallingInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResUserOrGroupFallingInterval.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserOrGroupFallingInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cermResUserOrGroupFallingInterval.setDescription("This object indicates the dampening interval time set for the falling threshold for the threshold configuration entry in this table. If the rising threshold value is configured but the falling interval value is not configured for the resource owner sub-type <-> resource user/group relationship, then default value would be taken. The default value is specific to the resource owner sub-type.")
_CermResUserTypeResOwnerTable_Object = MibTable
cermResUserTypeResOwnerTable = _CermResUserTypeResOwnerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 10)
)
if mibBuilder.loadTexts:
    cermResUserTypeResOwnerTable.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserTypeResOwnerTable.setDescription("This table contains an entry for each resource user type and resource owner relationship in the system. This table would be useful in getting list of resource owners in a particular resource user type and vice versa.")
_CermResUserTypeResOwnerEntry_Object = MibTableRow
cermResUserTypeResOwnerEntry = _CermResUserTypeResOwnerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 10, 1)
)
cermResUserTypeResOwnerEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ERM-MIB", "cermResUserTypeSubEntityId"),
    (0, "CISCO-ERM-MIB", "cermResUserTypeId"),
    (0, "CISCO-ERM-MIB", "cermResUserTypeResOwnerId"),
)
if mibBuilder.loadTexts:
    cermResUserTypeResOwnerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserTypeResOwnerEntry.setDescription("An entry containing a resource user type identifier and one of it's resource owners. Whenever a resource user type is registered with the ERM framework, <N> number of entries will be included in this table for the resource user type. Where, <N> is equal to the number of resource owners in the resource user type. Likewise, whenever a resource user type is unregistered from the ERM framework, then all entries corresponding to the resource user type will be removed from this table. The entPhysicalIndex represents the physical entity to which the resource user type and resource owner belong. Only 'module' class physical entities which run operating system with the ERM framework, are applicable here.")
_CermResUserTypeResOwnerId_Type = CermOwnerId
_CermResUserTypeResOwnerId_Object = MibTableColumn
cermResUserTypeResOwnerId = _CermResUserTypeResOwnerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 10, 1, 1),
    _CermResUserTypeResOwnerId_Type()
)
cermResUserTypeResOwnerId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResUserTypeResOwnerId.setStatus("current")
if mibBuilder.loadTexts:
    cermResUserTypeResOwnerId.setDescription("A unique identifier representing one of the resource owner in the resource user type. This object contains value of the cermResOwnerId in one of the entries in the cermResOwnerTable.")
_CermResMonitorTable_Object = MibTable
cermResMonitorTable = _CermResMonitorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 11)
)
if mibBuilder.loadTexts:
    cermResMonitorTable.setStatus("current")
if mibBuilder.loadTexts:
    cermResMonitorTable.setDescription("This table contains information about each resource monitor in the system.")
_CermResMonitorEntry_Object = MibTableRow
cermResMonitorEntry = _CermResMonitorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 11, 1)
)
cermResMonitorEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ERM-MIB", "cermResMonitorSubEntityId"),
    (0, "CISCO-ERM-MIB", "cermResMonitorId"),
)
if mibBuilder.loadTexts:
    cermResMonitorEntry.setStatus("current")
if mibBuilder.loadTexts:
    cermResMonitorEntry.setDescription("An entry containing information about a resource monitor in the system. Whenever a new resource monitor is registered with the ERM framework, an entry will be included in this table for the resource monitor. Likewise, whenever a resource monitor is unregistered from the ERM framework, the corresponding resource monitor entry will be removed from this table. The entPhysicalIndex represents the physical entity to which the resource monitor belongs. Only 'module' class physical entities which run operating system with the ERM framework, are applicable here.")
_CermResMonitorSubEntityId_Type = CermSubEntityId
_CermResMonitorSubEntityId_Object = MibTableColumn
cermResMonitorSubEntityId = _CermResMonitorSubEntityId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 11, 1, 1),
    _CermResMonitorSubEntityId_Type()
)
cermResMonitorSubEntityId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermResMonitorSubEntityId.setStatus("current")
if mibBuilder.loadTexts:
    cermResMonitorSubEntityId.setDescription("This object indicates the sub-entity (i.e. logical processing entity in a physical entity) in which the resource monitor is present.")
_CermResMonitorId_Type = CermMonitorId
_CermResMonitorId_Object = MibTableColumn
cermResMonitorId = _CermResMonitorId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 11, 1, 2),
    _CermResMonitorId_Type()
)
cermResMonitorId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermResMonitorId.setStatus("current")
if mibBuilder.loadTexts:
    cermResMonitorId.setDescription("This object indicates the resource monitor identifier.")


class _CermResMonitorName_Type(SnmpAdminString):
    """Custom type cermResMonitorName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CermResMonitorName_Type.__name__ = "SnmpAdminString"
_CermResMonitorName_Object = MibTableColumn
cermResMonitorName = _CermResMonitorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 11, 1, 3),
    _CermResMonitorName_Type()
)
cermResMonitorName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResMonitorName.setStatus("current")
if mibBuilder.loadTexts:
    cermResMonitorName.setDescription("This is a textual string containing name of the resource monitor.")
_CermResMonitorResOwnerResUserTable_Object = MibTable
cermResMonitorResOwnerResUserTable = _CermResMonitorResOwnerResUserTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 12)
)
if mibBuilder.loadTexts:
    cermResMonitorResOwnerResUserTable.setStatus("current")
if mibBuilder.loadTexts:
    cermResMonitorResOwnerResUserTable.setDescription("This table contains the following information: 1) resource owners being watched by each resource monitor. 2) resource users being watched by each resource monitor. 3) resource owner and resource user relationships being watched by each resource monitor.")
_CermResMonitorResOwnerResUserEntry_Object = MibTableRow
cermResMonitorResOwnerResUserEntry = _CermResMonitorResOwnerResUserEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 12, 1)
)
cermResMonitorResOwnerResUserEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ERM-MIB", "cermResMonitorSubEntityId"),
    (0, "CISCO-ERM-MIB", "cermResMonitorId"),
    (0, "CISCO-ERM-MIB", "cermResMonitorResOwnerId"),
    (0, "CISCO-ERM-MIB", "cermResMonitorResUserTypeId"),
    (0, "CISCO-ERM-MIB", "cermResMonitorResUserId"),
)
if mibBuilder.loadTexts:
    cermResMonitorResOwnerResUserEntry.setStatus("current")
if mibBuilder.loadTexts:
    cermResMonitorResOwnerResUserEntry.setDescription("An entry containing any of the following information: 1) one of the resource owners being watched by a resource monitor. 2) one of the resource users being watched by a resource monitor. 3) one of the resource owner and resource user relationships being watched by a resource monitor. Whenever a resource monitor starts watching a resource owner or resource user or resource owner <-> resource user relationship, an entry will be included in this table for the resource monitor. The entPhysicalIndex represents the physical entity to which the resource monitor belongs. Only 'module' class physical entities which run operating system with the ERM framework, are applicable here.")
_CermResMonitorResOwnerId_Type = CermOwnerIdOrZero
_CermResMonitorResOwnerId_Object = MibTableColumn
cermResMonitorResOwnerId = _CermResMonitorResOwnerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 12, 1, 1),
    _CermResMonitorResOwnerId_Type()
)
cermResMonitorResOwnerId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermResMonitorResOwnerId.setStatus("current")
if mibBuilder.loadTexts:
    cermResMonitorResOwnerId.setDescription("This object identifies the resource owner which is being monitored by the resource monitor. The value of this object would be 0 in the entry where only the resource user (not the resource owner and resource user relationship) being watched by the resource monitor. In case of non-zero value, this object indicates the cermResOwnerId object value for one of the resource owner entry in the cermResOwnerTable.")
_CermResMonitorResUserTypeId_Type = CermUserTypeIdOrZero
_CermResMonitorResUserTypeId_Object = MibTableColumn
cermResMonitorResUserTypeId = _CermResMonitorResUserTypeId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 12, 1, 2),
    _CermResMonitorResUserTypeId_Type()
)
cermResMonitorResUserTypeId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermResMonitorResUserTypeId.setStatus("current")
if mibBuilder.loadTexts:
    cermResMonitorResUserTypeId.setDescription("This object identifies the resource user type of the resource user which is being monitored by the resource monitor. The value of this object would be 0 in the entry where only the resource owner (not the resource owner and resource user relationship) being watched by the resource monitor. In case of non-zero value, this object indicates the cermResUserTypeId object value for one of the resource user type entry in the cermResUserTypeTable.")
_CermResMonitorResUserId_Type = CermUserIdOrZero
_CermResMonitorResUserId_Object = MibTableColumn
cermResMonitorResUserId = _CermResMonitorResUserId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 12, 1, 3),
    _CermResMonitorResUserId_Type()
)
cermResMonitorResUserId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermResMonitorResUserId.setStatus("current")
if mibBuilder.loadTexts:
    cermResMonitorResUserId.setDescription("This object identifies the resource user which is being monitored by the resource monitor. The value of this object would be 0 in the entry where only the resource owner (not the resource owner and resource user relationship) being watched by the resource monitor. In case of non-zero value, this object indicates the cermResUserId object value for one of the resource user entry in the cermResUserTable.")


class _CermResMonitorResPolicyName_Type(SnmpAdminString):
    """Custom type cermResMonitorResPolicyName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CermResMonitorResPolicyName_Type.__name__ = "SnmpAdminString"
_CermResMonitorResPolicyName_Object = MibTableColumn
cermResMonitorResPolicyName = _CermResMonitorResPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 12, 1, 4),
    _CermResMonitorResPolicyName_Type()
)
cermResMonitorResPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResMonitorResPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cermResMonitorResPolicyName.setDescription("This object indicates the policy name corresponding to the resource owner <-> resource user relationship being watched by the resource monitor. If there is no corresponding applied resource policy for the resource owner and resource user in the entry, then this object will contain zero-length string. This object indicates the cermPolicyName object value in one of the resource policy entry in the cermConfigPolicyTable.")
_CermResMonitorPolicyTable_Object = MibTable
cermResMonitorPolicyTable = _CermResMonitorPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 13)
)
if mibBuilder.loadTexts:
    cermResMonitorPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cermResMonitorPolicyTable.setDescription("This table contains an entry for each resource policy being watched by each resource monitor in the system. This table will be useful to get the name of all the resource policies being watched by a particular resource monitor. If a resource monitor doesn't watch any resource policy, then this table will not have any entry for the resource monitor.")
_CermResMonitorPolicyEntry_Object = MibTableRow
cermResMonitorPolicyEntry = _CermResMonitorPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 13, 1)
)
cermResMonitorPolicyEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ERM-MIB", "cermResMonitorSubEntityId"),
    (0, "CISCO-ERM-MIB", "cermResMonitorId"),
    (0, "CISCO-ERM-MIB", "cermResMonitorPolicyName"),
)
if mibBuilder.loadTexts:
    cermResMonitorPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cermResMonitorPolicyEntry.setDescription("An entry containing one of the resource policies being watched by a particular resource monitor. Whenever a resource monitor starts watching a resource policy, an entry will be added into this table, for the resource monitor <-> resource policy relationship. The entPhysicalIndex represents the physical entity to which the resource monitor belongs. Only 'module' class physical entities which run operating system with the ERM framework, are applicable here.")


class _CermResMonitorPolicyName_Type(SnmpAdminString):
    """Custom type cermResMonitorPolicyName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CermResMonitorPolicyName_Type.__name__ = "SnmpAdminString"
_CermResMonitorPolicyName_Object = MibTableColumn
cermResMonitorPolicyName = _CermResMonitorPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 2, 13, 1, 1),
    _CermResMonitorPolicyName_Type()
)
cermResMonitorPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermResMonitorPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cermResMonitorPolicyName.setDescription("This is a textual string indicating name of a resource policy being watched by the resource monitor. This object will contain the cermPolicyName object value in one of the resource policy entry in the cermConfigPolicyTable.")
_CermConfig_ObjectIdentity = ObjectIdentity
cermConfig = _CermConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3)
)
_CermConfigPolicyTable_Object = MibTable
cermConfigPolicyTable = _CermConfigPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cermConfigPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cermConfigPolicyTable.setDescription("This table contains information about each resource policy configured in the system. Resource Policy will contain threshold configurations for a set of resource owners. Each threshold configuration must specify the threshold severity and the rising threshold value which are mandatory. The rising interval time, falling threshold value and falling interval time are optional for the threshold configuration. Only one local resource policy can be applied for a resource user or resource group, at any point in time. The global resource policy cannot be applied for a resource user or resource group. Whenever a resource policy is applied to a resource user instance, each threshold configuration in the resource policy will be applied to all relevant resource owner and resource user relationships.")
_CermConfigPolicyEntry_Object = MibTableRow
cermConfigPolicyEntry = _CermConfigPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 1, 1)
)
cermConfigPolicyEntry.setIndexNames(
    (0, "CISCO-ERM-MIB", "cermPolicyName"),
)
if mibBuilder.loadTexts:
    cermConfigPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cermConfigPolicyEntry.setDescription("An entry containing information about a resource policy. Whenever a new resource policy is configured in the system, an entry will be added in this table for the resource policy. Likewise, whenever a resource policy is unconfigured, corresponding entry for the resource policy will be removed from this table.")


class _CermPolicyName_Type(SnmpAdminString):
    """Custom type cermPolicyName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CermPolicyName_Type.__name__ = "SnmpAdminString"
_CermPolicyName_Object = MibTableColumn
cermPolicyName = _CermPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 1, 1, 1),
    _CermPolicyName_Type()
)
cermPolicyName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyName.setDescription("This is textual string containing name of the resource policy. The resource policy name should be unique for each resource policy configured in the system.")


class _CermPolicyIsGlobal_Type(TruthValue):
    """Custom type cermPolicyIsGlobal based on TruthValue"""
    defaultValue = 2


_CermPolicyIsGlobal_Type.__name__ = "TruthValue"
_CermPolicyIsGlobal_Object = MibTableColumn
cermPolicyIsGlobal = _CermPolicyIsGlobal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 1, 1, 2),
    _CermPolicyIsGlobal_Type()
)
cermPolicyIsGlobal.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cermPolicyIsGlobal.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyIsGlobal.setDescription("This is a flag indicating whether the resource policy is a global resource policy or not. For global resource policies, this object value would be 'true'. This object value cannot be changed after creating the resource policy.")


class _CermPolicyUserTypeName_Type(SnmpAdminString):
    """Custom type cermPolicyUserTypeName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CermPolicyUserTypeName_Type.__name__ = "SnmpAdminString"
_CermPolicyUserTypeName_Object = MibTableColumn
cermPolicyUserTypeName = _CermPolicyUserTypeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 1, 1, 3),
    _CermPolicyUserTypeName_Type()
)
cermPolicyUserTypeName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cermPolicyUserTypeName.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyUserTypeName.setDescription("This is a textual string indicating the resource user type name for the resource policy. For a global resource policy, this object will have zero-length string. For a local resource policy, this object will contain name of the resource user type for the resource policy. The resource user type name for a resource policy, cannot be changed after creating the resource policy.")


class _CermPolicyLoggingEnabled_Type(TruthValue):
    """Custom type cermPolicyLoggingEnabled based on TruthValue"""
    defaultValue = 1


_CermPolicyLoggingEnabled_Type.__name__ = "TruthValue"
_CermPolicyLoggingEnabled_Object = MibTableColumn
cermPolicyLoggingEnabled = _CermPolicyLoggingEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 1, 1, 4),
    _CermPolicyLoggingEnabled_Type()
)
cermPolicyLoggingEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cermPolicyLoggingEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyLoggingEnabled.setDescription("This is a flag indicating whether syslog is enabled for the resource policy or not.")


class _CermPolicySnmpNotifEnabled_Type(TruthValue):
    """Custom type cermPolicySnmpNotifEnabled based on TruthValue"""
    defaultValue = 1


_CermPolicySnmpNotifEnabled_Type.__name__ = "TruthValue"
_CermPolicySnmpNotifEnabled_Object = MibTableColumn
cermPolicySnmpNotifEnabled = _CermPolicySnmpNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 1, 1, 5),
    _CermPolicySnmpNotifEnabled_Type()
)
cermPolicySnmpNotifEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cermPolicySnmpNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicySnmpNotifEnabled.setDescription("This is a flag indicating whether SNMP notifications are enabled for the resource policy or not. If this object value is set to 'true', all notifications related to the resource policy will be sent to all remote hosts which are configured to get SNMP notifications from the managed device.")


class _CermPolicyStorageType_Type(StorageType):
    """Custom type cermPolicyStorageType based on StorageType"""
    defaultValue = 3


_CermPolicyStorageType_Type.__name__ = "StorageType"
_CermPolicyStorageType_Object = MibTableColumn
cermPolicyStorageType = _CermPolicyStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 1, 1, 6),
    _CermPolicyStorageType_Type()
)
cermPolicyStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cermPolicyStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyStorageType.setDescription("This object indicates the storage type of this conceptual row. If it is set to 'nonVolatile', this entry can be saved into non-volatile memory.")
_CermPolicyRowStatus_Type = RowStatus
_CermPolicyRowStatus_Object = MibTableColumn
cermPolicyRowStatus = _CermPolicyRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 1, 1, 7),
    _CermPolicyRowStatus_Type()
)
cermPolicyRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cermPolicyRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyRowStatus.setDescription("This object indicates the status of the conceptual row in the cermConfigPolicyTable. To create a new entry (i.e. creating a new resource policy) in the cermConfigPolicyTable, this object has to be set to 'createAndGo' after setting all mandatory columnar objects for the corresponding entry. Setting the status to 'createAndGo' will fail if any of the columnar objects in the same row does not have acceptable value. If it succeeds, status of this row will be set to 'active'. To delete an existing resource policy, this object has to be set to 'destroy'. Deletion may fail if the resource policy is being configured by any other user or the resource policy has been associated with any resource user instance.")
_CermConfigPolicyResOwnerThreshTable_Object = MibTable
cermConfigPolicyResOwnerThreshTable = _CermConfigPolicyResOwnerThreshTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cermConfigPolicyResOwnerThreshTable.setStatus("current")
if mibBuilder.loadTexts:
    cermConfigPolicyResOwnerThreshTable.setDescription("This table contains information about each threshold configuration in each resource policy in the cermConfigPolicyTable. This table can be used to configure threshold details (i.e. threshold severity, rising threshold value, falling threshold value, rising interval time and falling interval time) for a resource policy in the cermConfigPolicyTable.")
_CermConfigPolicyResOwnerThreshEntry_Object = MibTableRow
cermConfigPolicyResOwnerThreshEntry = _CermConfigPolicyResOwnerThreshEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 2, 1)
)
cermConfigPolicyResOwnerThreshEntry.setIndexNames(
    (0, "CISCO-ERM-MIB", "cermPolicyName"),
    (0, "CISCO-ERM-MIB", "cermPolicyPhysicalIndex"),
    (0, "CISCO-ERM-MIB", "cermPolicyResOwnerSubEntityId"),
    (0, "CISCO-ERM-MIB", "cermPolicyResOwnerId"),
    (0, "CISCO-ERM-MIB", "cermPolicyResOwnerSubTypeId"),
    (0, "CISCO-ERM-MIB", "cermPolicyIsUserGlobal"),
    (0, "CISCO-ERM-MIB", "cermPolicyThresholdSeverity"),
)
if mibBuilder.loadTexts:
    cermConfigPolicyResOwnerThreshEntry.setStatus("current")
if mibBuilder.loadTexts:
    cermConfigPolicyResOwnerThreshEntry.setDescription("An entry containing threshold configuration details for a resource owner sub-type, for a particular resource policy. Whenever a new threshold configuration is added in the resource policy, an entry wil be created in this table for the threshold configuration for the resource policy. Likewise, whenever a threshold configuration is removed from the resource policy, the corresponding entry will be removed from this table. The cermPolicyPhysicalIndex represents the physical entity to which the resource owner belongs. Only 'module' class physical entities which run operating system with the ERM framework, are applicable here.")
_CermPolicyPhysicalIndex_Type = PhysicalIndex
_CermPolicyPhysicalIndex_Object = MibTableColumn
cermPolicyPhysicalIndex = _CermPolicyPhysicalIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 2, 1, 1),
    _CermPolicyPhysicalIndex_Type()
)
cermPolicyPhysicalIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermPolicyPhysicalIndex.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyPhysicalIndex.setDescription("This object uniquely identifies the physical entity to which the threshold configuration belongs. This objects indicates the entPhysicalIndex value (in the entPhysicalTable) for the corresponding physical entity.")
_CermPolicyResOwnerSubEntityId_Type = CermSubEntityId
_CermPolicyResOwnerSubEntityId_Object = MibTableColumn
cermPolicyResOwnerSubEntityId = _CermPolicyResOwnerSubEntityId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 2, 1, 2),
    _CermPolicyResOwnerSubEntityId_Type()
)
cermPolicyResOwnerSubEntityId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermPolicyResOwnerSubEntityId.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyResOwnerSubEntityId.setDescription("This object indicates the sub-entity (i.e. logical processing entity in a physical entity) in which the resource owner is present. This object indicates the cermResOwnerSubEntityId value (in the cermResOwnerTable) for the resource owner.")
_CermPolicyResOwnerId_Type = CermOwnerId
_CermPolicyResOwnerId_Object = MibTableColumn
cermPolicyResOwnerId = _CermPolicyResOwnerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 2, 1, 3),
    _CermPolicyResOwnerId_Type()
)
cermPolicyResOwnerId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermPolicyResOwnerId.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyResOwnerId.setDescription("This object identifies the resource owner for which the threshold is configured. This object indicates the cermResOwnerId value (in the cermResOwnerTable) for the corresponding resource owner.")
_CermPolicyResOwnerSubTypeId_Type = Unsigned32
_CermPolicyResOwnerSubTypeId_Object = MibTableColumn
cermPolicyResOwnerSubTypeId = _CermPolicyResOwnerSubTypeId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 2, 1, 4),
    _CermPolicyResOwnerSubTypeId_Type()
)
cermPolicyResOwnerSubTypeId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermPolicyResOwnerSubTypeId.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyResOwnerSubTypeId.setDescription("This object identifies the resource owner sub-type for which threshold is configured. For example, 'processor' and 'io' are sub-types of the 'memory' resource owner. Each resource owner sub-type may have different threshold configuration. If the resource owner does not have any sub-type, then value of this object would be zero. This object indicates the 'cermResOwnerSubTypeId' value (in the cermResOwnerSubTypeTable) for the corresponding resource owner sub-type.")
_CermPolicyIsUserGlobal_Type = TruthValue
_CermPolicyIsUserGlobal_Object = MibTableColumn
cermPolicyIsUserGlobal = _CermPolicyIsUserGlobal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 2, 1, 5),
    _CermPolicyIsUserGlobal_Type()
)
cermPolicyIsUserGlobal.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermPolicyIsUserGlobal.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyIsUserGlobal.setDescription("This is a flag indicating whether the threshold configuration is for per user global thresholding or user local thresholding. For per user global threshold configuration, value of this object would be 'true'. For system global and user local threshold configuration, value of this object would be 'false'.")
_CermPolicyThresholdSeverity_Type = CermThresholdSeverity
_CermPolicyThresholdSeverity_Object = MibTableColumn
cermPolicyThresholdSeverity = _CermPolicyThresholdSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 2, 1, 6),
    _CermPolicyThresholdSeverity_Type()
)
cermPolicyThresholdSeverity.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermPolicyThresholdSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyThresholdSeverity.setDescription("This object identifies the threshold severity set for the threshold configuration. For a minor threshold configuration, value of this object would be 'minor'. For major threshold configuration, value of this object would be 'major'. For critical threshold configuration, value of this object would be 'critical'.")
_CermPolicyRisingThreshold_Type = CermThreshold
_CermPolicyRisingThreshold_Object = MibTableColumn
cermPolicyRisingThreshold = _CermPolicyRisingThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 2, 1, 7),
    _CermPolicyRisingThreshold_Type()
)
cermPolicyRisingThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cermPolicyRisingThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyRisingThreshold.setDescription("This object indicates the rising threshold value set for the threshold configuration entry. Lets assume that system global threshold value (in percentage) for 'io' memory resource owner is set to 60% as minor rising threshold value, 70% as major rising threshold value and 90% as critical rising threshold value. When the total 'io' memory utilization exceeds the 60% threshold limit, a minor 'up' notification will be sent to relevant resource user(s). When the total 'io' memory utilization exceeds the 70% threshold limit, a major 'up' notification will be sent to relevant resource user(s). When it exceeds the 90% threshold limit, a critical 'up' notification will be sent to relevant resource user(s). The rising threshold value is mandatory for any threshold configuration entry in the cermConfigPolicyResOwnerThreshTable.")


class _CermPolicyRisingInterval_Type(CermDampenInterval):
    """Custom type cermPolicyRisingInterval based on CermDampenInterval"""
    defaultValue = 0


_CermPolicyRisingInterval_Type.__name__ = "CermDampenInterval"
_CermPolicyRisingInterval_Object = MibTableColumn
cermPolicyRisingInterval = _CermPolicyRisingInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 2, 1, 8),
    _CermPolicyRisingInterval_Type()
)
cermPolicyRisingInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cermPolicyRisingInterval.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyRisingInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cermPolicyRisingInterval.setDescription("This object indicates the dampening interval for the rising threshold, for the threshold configuration. That means, an interval during which variations in the rising and falling threshold values are not notified to any resource user(s). If the dampening interval for the rising threshold is not configured, it will contain zero.")


class _CermPolicyFallingThreshold_Type(CermThresholdOrZero):
    """Custom type cermPolicyFallingThreshold based on CermThresholdOrZero"""
    defaultValue = 0


_CermPolicyFallingThreshold_Type.__name__ = "CermThresholdOrZero"
_CermPolicyFallingThreshold_Object = MibTableColumn
cermPolicyFallingThreshold = _CermPolicyFallingThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 2, 1, 9),
    _CermPolicyFallingThreshold_Type()
)
cermPolicyFallingThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cermPolicyFallingThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyFallingThreshold.setDescription("This object indicates the falling threshold value set for the threshold configuration. Lets assume that system global threshold value (in percentage) for 'io' memory resource owner is set to 10% as minor falling threshold value, 20% as major falling threshold value and 30% as critical falling threshold value. When the total 'io' memory utilization falls below 10%, a minor 'down' notification will be sent to relevant resource user(s). When the total 'io' memory utilization falls below 20%, a major 'down' notification will be sent to relevant resource user(s). When it falls below 30%, a critical 'down' notification will be sent to relevant resource user(s). The 'down' notification will be sent only if corresponding 'up' notification has already been sent to relevant resource user(s). Zero value for this object indicates that the falling threshold value is not configured.")


class _CermPolicyFallingInterval_Type(CermDampenInterval):
    """Custom type cermPolicyFallingInterval based on CermDampenInterval"""
    defaultValue = 0


_CermPolicyFallingInterval_Type.__name__ = "CermDampenInterval"
_CermPolicyFallingInterval_Object = MibTableColumn
cermPolicyFallingInterval = _CermPolicyFallingInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 2, 1, 10),
    _CermPolicyFallingInterval_Type()
)
cermPolicyFallingInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cermPolicyFallingInterval.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyFallingInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cermPolicyFallingInterval.setDescription("This object indicates the dampening interval for the falling threshold for the threshold configuration. That means, an interval during which variations in the rising and falling threshold values are not notified to the resource user(s). If the dampening interval for the falling threshold is not configured, it will contain zero.")


class _CermPolicyResOwnerThreshStorageType_Type(StorageType):
    """Custom type cermPolicyResOwnerThreshStorageType based on StorageType"""
    defaultValue = 3


_CermPolicyResOwnerThreshStorageType_Type.__name__ = "StorageType"
_CermPolicyResOwnerThreshStorageType_Object = MibTableColumn
cermPolicyResOwnerThreshStorageType = _CermPolicyResOwnerThreshStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 2, 1, 11),
    _CermPolicyResOwnerThreshStorageType_Type()
)
cermPolicyResOwnerThreshStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cermPolicyResOwnerThreshStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyResOwnerThreshStorageType.setDescription("This object indicates the storage type of this conceptual row. If it is set to 'nonVolatile', this entry can be saved into non-volatile memory.")
_CermPolicyResOwnerThreshRowStatus_Type = RowStatus
_CermPolicyResOwnerThreshRowStatus_Object = MibTableColumn
cermPolicyResOwnerThreshRowStatus = _CermPolicyResOwnerThreshRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 2, 1, 12),
    _CermPolicyResOwnerThreshRowStatus_Type()
)
cermPolicyResOwnerThreshRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cermPolicyResOwnerThreshRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyResOwnerThreshRowStatus.setDescription("This object indicates the status of the conceptual row in the cermConfigPolicyResOwnerThreshTable. To create a new entry (i.e. adding a new threshold configuration for the resource policy) in the cermConfigPolicyResOwnerThreshTable, this object has to be set to 'createAndGo'. Setting the status to 'createAndGo' will fail if any columnar object in the same row does not have acceptable value. If it succeeds, status of this row will be set to 'active'. To delete an existing threshold configuration in the resource policy, this object value to be set to 'destroy'.")
_CermConfigResGroupTable_Object = MibTable
cermConfigResGroupTable = _CermConfigResGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 3)
)
if mibBuilder.loadTexts:
    cermConfigResGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cermConfigResGroupTable.setDescription("This table contains information about each resource group created by the user in the system. This table is used to create or delete a resource group in the system.")
_CermConfigResGroupEntry_Object = MibTableRow
cermConfigResGroupEntry = _CermConfigResGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 3, 1)
)
cermConfigResGroupEntry.setIndexNames(
    (0, "CISCO-ERM-MIB", "cermConfigResGroupName"),
)
if mibBuilder.loadTexts:
    cermConfigResGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cermConfigResGroupEntry.setDescription("An entry containing a resource group name and its resource user type name. Whenever a new resource group is configured by the user, an entry will be created for the resource group in this table. Likewise, whenever a resource group is unconfigured by the user, the corresponding resource group entry will be removed from this table.")


class _CermConfigResGroupName_Type(SnmpAdminString):
    """Custom type cermConfigResGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 48),
    )


_CermConfigResGroupName_Type.__name__ = "SnmpAdminString"
_CermConfigResGroupName_Object = MibTableColumn
cermConfigResGroupName = _CermConfigResGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 3, 1, 1),
    _CermConfigResGroupName_Type()
)
cermConfigResGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermConfigResGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cermConfigResGroupName.setDescription("This is a textual string containing name of the resource group. The name is unique for each resource group available in the system.")


class _CermConfigResGroupUserTypeName_Type(SnmpAdminString):
    """Custom type cermConfigResGroupUserTypeName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CermConfigResGroupUserTypeName_Type.__name__ = "SnmpAdminString"
_CermConfigResGroupUserTypeName_Object = MibTableColumn
cermConfigResGroupUserTypeName = _CermConfigResGroupUserTypeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 3, 1, 2),
    _CermConfigResGroupUserTypeName_Type()
)
cermConfigResGroupUserTypeName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cermConfigResGroupUserTypeName.setStatus("current")
if mibBuilder.loadTexts:
    cermConfigResGroupUserTypeName.setDescription("This is a textual string containing name of the resource user type to which the resource group belongs. Only the resource user instance of the same resource user type, can be added into the resource group.")


class _CermConfigResGroupStorageType_Type(StorageType):
    """Custom type cermConfigResGroupStorageType based on StorageType"""
    defaultValue = 3


_CermConfigResGroupStorageType_Type.__name__ = "StorageType"
_CermConfigResGroupStorageType_Object = MibTableColumn
cermConfigResGroupStorageType = _CermConfigResGroupStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 3, 1, 3),
    _CermConfigResGroupStorageType_Type()
)
cermConfigResGroupStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cermConfigResGroupStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cermConfigResGroupStorageType.setDescription("This object indicates the storage type of this conceptual row. If it is set to 'nonVolatile', this entry can be saved into non-volatile memory.")
_CermConfigResGroupRowStatus_Type = RowStatus
_CermConfigResGroupRowStatus_Object = MibTableColumn
cermConfigResGroupRowStatus = _CermConfigResGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 3, 1, 4),
    _CermConfigResGroupRowStatus_Type()
)
cermConfigResGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cermConfigResGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cermConfigResGroupRowStatus.setDescription("This object indicates the status of the conceptual row in the cermConfigResGroupTable. To create a new row (i.e. creating a new resource group) in this table, this object has to be set to 'createAndGo'. If it succeeds, status of the row will be set to 'active'. To delete an existing resource group, this object has to be set to 'destroy'.")
_CermConfigResGroupUserTable_Object = MibTable
cermConfigResGroupUserTable = _CermConfigResGroupUserTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 4)
)
if mibBuilder.loadTexts:
    cermConfigResGroupUserTable.setStatus("current")
if mibBuilder.loadTexts:
    cermConfigResGroupUserTable.setDescription("This table has list of resource user instances added into each resource group.")
_CermConfigResGroupUserEntry_Object = MibTableRow
cermConfigResGroupUserEntry = _CermConfigResGroupUserEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 4, 1)
)
cermConfigResGroupUserEntry.setIndexNames(
    (0, "CISCO-ERM-MIB", "cermConfigResGroupName"),
    (0, "CISCO-ERM-MIB", "cermConfigResGroupUserName"),
)
if mibBuilder.loadTexts:
    cermConfigResGroupUserEntry.setStatus("current")
if mibBuilder.loadTexts:
    cermConfigResGroupUserEntry.setDescription("An entry containing a resource group name and one of it's resource user instance name. Whenever a resource user instance is added into the resource group by the user, an entry will be created in this table. Likewise, whenever a resource user instance is removed from the resource group, the corresponding entry in this table will be removed.")


class _CermConfigResGroupUserName_Type(SnmpAdminString):
    """Custom type cermConfigResGroupUserName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CermConfigResGroupUserName_Type.__name__ = "SnmpAdminString"
_CermConfigResGroupUserName_Object = MibTableColumn
cermConfigResGroupUserName = _CermConfigResGroupUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 4, 1, 1),
    _CermConfigResGroupUserName_Type()
)
cermConfigResGroupUserName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermConfigResGroupUserName.setStatus("current")
if mibBuilder.loadTexts:
    cermConfigResGroupUserName.setDescription("This is a textual string containing name of the resource user instance in the resource group. The resource user instance need not exist in the system when the resource group is configured.")


class _CermConfigResGroupUserStorageType_Type(StorageType):
    """Custom type cermConfigResGroupUserStorageType based on StorageType"""
    defaultValue = 3


_CermConfigResGroupUserStorageType_Type.__name__ = "StorageType"
_CermConfigResGroupUserStorageType_Object = MibTableColumn
cermConfigResGroupUserStorageType = _CermConfigResGroupUserStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 4, 1, 2),
    _CermConfigResGroupUserStorageType_Type()
)
cermConfigResGroupUserStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cermConfigResGroupUserStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cermConfigResGroupUserStorageType.setDescription("This object indicates the storage type of this conceptual row. If it is set to 'nonVolatile', this entry can be saved into non-volatile memory.")
_CermConfigResGroupUserRowStatus_Type = RowStatus
_CermConfigResGroupUserRowStatus_Object = MibTableColumn
cermConfigResGroupUserRowStatus = _CermConfigResGroupUserRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 4, 1, 3),
    _CermConfigResGroupUserRowStatus_Type()
)
cermConfigResGroupUserRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cermConfigResGroupUserRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cermConfigResGroupUserRowStatus.setDescription("This object indicates the status of the conceptual row in the cermConfigResGroupUserTable. To create a new row (i.e. adding a new resource user instance) in the cermConfigResGroupUserTable, this object has to be set to 'createAndGo'. Setting the status to 'createAndGo' will fail if the given resource group is not yet created (i.e. not available in the cermConfigResGroupTable) or given resource user instance index is already exist. If it succeeds, status of the row will be set to 'active'. To delete an resource user instance from the resource group, this object has to be set to 'destroy'.")
_CermConfigPolicyApplyTable_Object = MibTable
cermConfigPolicyApplyTable = _CermConfigPolicyApplyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 5)
)
if mibBuilder.loadTexts:
    cermConfigPolicyApplyTable.setStatus("current")
if mibBuilder.loadTexts:
    cermConfigPolicyApplyTable.setDescription("This table has a list of resource users (or groups) for which local resource policies are applied in the system. The main purpose of this table is to apply a local resource policy for a resource user or resource group.")
_CermConfigPolicyApplyEntry_Object = MibTableRow
cermConfigPolicyApplyEntry = _CermConfigPolicyApplyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 5, 1)
)
cermConfigPolicyApplyEntry.setIndexNames(
    (0, "CISCO-ERM-MIB", "cermPolicyApplyUserOrGroupName"),
    (0, "CISCO-ERM-MIB", "cermPolicyApplyUserOrGroupFlag"),
)
if mibBuilder.loadTexts:
    cermConfigPolicyApplyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cermConfigPolicyApplyEntry.setDescription("An entry containing a resource user (or group) name and a local resource policy name applied to the resource user (or group). Whenever a policy is applied to a resource user (or group), an entry will be created in this table. Likewise, whenever a policy applied to a resource user (or group) is removed, the corresponding entry will be removed.")


class _CermPolicyApplyUserOrGroupName_Type(SnmpAdminString):
    """Custom type cermPolicyApplyUserOrGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CermPolicyApplyUserOrGroupName_Type.__name__ = "SnmpAdminString"
_CermPolicyApplyUserOrGroupName_Object = MibTableColumn
cermPolicyApplyUserOrGroupName = _CermPolicyApplyUserOrGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 5, 1, 1),
    _CermPolicyApplyUserOrGroupName_Type()
)
cermPolicyApplyUserOrGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermPolicyApplyUserOrGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyApplyUserOrGroupName.setDescription("This is a textual string containing name of the resource user (or resource group) for which the resource policy is applied. A resource user (or group) cannot be associated with more than one resource policies. In other words, more than one resource polices cannot be applied to a resource user (or group) at any point in time.")
_CermPolicyApplyUserOrGroupFlag_Type = CermUserOrGroup
_CermPolicyApplyUserOrGroupFlag_Object = MibTableColumn
cermPolicyApplyUserOrGroupFlag = _CermPolicyApplyUserOrGroupFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 5, 1, 2),
    _CermPolicyApplyUserOrGroupFlag_Type()
)
cermPolicyApplyUserOrGroupFlag.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cermPolicyApplyUserOrGroupFlag.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyApplyUserOrGroupFlag.setDescription("This is a flag indicating whether the cermPolicyApplyUserOrGroupName is a resource user name or resource group name. For resource group name, this object has to be set to 'group'.")


class _CermPolicyApplyPolicyName_Type(SnmpAdminString):
    """Custom type cermPolicyApplyPolicyName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CermPolicyApplyPolicyName_Type.__name__ = "SnmpAdminString"
_CermPolicyApplyPolicyName_Object = MibTableColumn
cermPolicyApplyPolicyName = _CermPolicyApplyPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 5, 1, 3),
    _CermPolicyApplyPolicyName_Type()
)
cermPolicyApplyPolicyName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cermPolicyApplyPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyApplyPolicyName.setDescription("A textual string indicating name of the resource policy which is applied for the resource user (or resource group). This object indicates the cermPolicyName, in the cermConfigPolicyTable, applied to the resource user (or group) name.")


class _CermPolicyApplyStorageType_Type(StorageType):
    """Custom type cermPolicyApplyStorageType based on StorageType"""
    defaultValue = 3


_CermPolicyApplyStorageType_Type.__name__ = "StorageType"
_CermPolicyApplyStorageType_Object = MibTableColumn
cermPolicyApplyStorageType = _CermPolicyApplyStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 5, 1, 4),
    _CermPolicyApplyStorageType_Type()
)
cermPolicyApplyStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cermPolicyApplyStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyApplyStorageType.setDescription("This object indicates the storage type of this conceptual row. If it is set to 'nonVolatile', this entry can be saved into non-volatile memory.")
_CermPolicyApplyRowStatus_Type = RowStatus
_CermPolicyApplyRowStatus_Object = MibTableColumn
cermPolicyApplyRowStatus = _CermPolicyApplyRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 3, 5, 1, 5),
    _CermPolicyApplyRowStatus_Type()
)
cermPolicyApplyRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cermPolicyApplyRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cermPolicyApplyRowStatus.setDescription("This object indicates the status of the row in the cermConfigPolicyApplyTable. To create a new entry (i.e. applying a resource policy to a resource group or resource user) in the cermConfigPolicyApplyTable, this object has to be set to 'createAndGo'. Setting the status to 'createAndGo' will fail if any columnar object in the same row does not have acceptable value (for example, the specified resource policy name does not exist in the cermConfigPolicyTable). If it succeeds, status of the row will be set to 'active'. To delete a row in the table (i.e. unconfiguring a policy for a resource group/user), this object has to be set to 'destroy'.")
_CermNotifObjects_ObjectIdentity = ObjectIdentity
cermNotifObjects = _CermNotifObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 4)
)
_CermNotifsThresholdSeverity_Type = CermThresholdSeverity
_CermNotifsThresholdSeverity_Object = MibScalar
cermNotifsThresholdSeverity = _CermNotifsThresholdSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 4, 1),
    _CermNotifsThresholdSeverity_Type()
)
cermNotifsThresholdSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermNotifsThresholdSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cermNotifsThresholdSeverity.setDescription("This object indicates the severity of the threshold configuration.")
_CermNotifsThresholdIsUserGlob_Type = TruthValue
_CermNotifsThresholdIsUserGlob_Object = MibScalar
cermNotifsThresholdIsUserGlob = _CermNotifsThresholdIsUserGlob_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 4, 2),
    _CermNotifsThresholdIsUserGlob_Type()
)
cermNotifsThresholdIsUserGlob.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermNotifsThresholdIsUserGlob.setStatus("current")
if mibBuilder.loadTexts:
    cermNotifsThresholdIsUserGlob.setDescription("This object indicates whether the threshold configuration is per user global thresholding or not.")
_CermNotifsThresholdValue_Type = CermThreshold
_CermNotifsThresholdValue_Object = MibScalar
cermNotifsThresholdValue = _CermNotifsThresholdValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 4, 3),
    _CermNotifsThresholdValue_Type()
)
cermNotifsThresholdValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermNotifsThresholdValue.setStatus("current")
if mibBuilder.loadTexts:
    cermNotifsThresholdValue.setDescription("This object indicates the rising (or falling) threshold value.")
_CermNotifsDirection_Type = CermNotificationDirection
_CermNotifsDirection_Object = MibScalar
cermNotifsDirection = _CermNotifsDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 4, 4),
    _CermNotifsDirection_Type()
)
cermNotifsDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermNotifsDirection.setStatus("current")
if mibBuilder.loadTexts:
    cermNotifsDirection.setDescription("This object indicates the direction of the ERM notification.")
_CermNotifsPolicyName_Type = SnmpAdminString
_CermNotifsPolicyName_Object = MibScalar
cermNotifsPolicyName = _CermNotifsPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 4, 5),
    _CermNotifsPolicyName_Type()
)
cermNotifsPolicyName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cermNotifsPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cermNotifsPolicyName.setDescription("This object indicates the name of the resource policy.")
_CermNotifControlObjects_ObjectIdentity = ObjectIdentity
cermNotifControlObjects = _CermNotifControlObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 5)
)


class _CermNotifsEnabled_Type(TruthValue):
    """Custom type cermNotifsEnabled based on TruthValue"""
    defaultValue = 2


_CermNotifsEnabled_Type.__name__ = "TruthValue"
_CermNotifsEnabled_Object = MibScalar
cermNotifsEnabled = _CermNotifsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 1, 5, 1),
    _CermNotifsEnabled_Type()
)
cermNotifsEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cermNotifsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cermNotifsEnabled.setDescription("This object indicates whether generation of traps for ERM policy violation notifications are allowed or not. When this object is set to 'true', it allows generation of traps for the ERM policy violation related notifications ciscoErmGlobalPolicyViolation and ciscoErmLocalPolicyViolation.")
_CiscoErmMIBConform_ObjectIdentity = ObjectIdentity
ciscoErmMIBConform = _CiscoErmMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 2)
)
_CiscoErmMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoErmMIBCompliances = _CiscoErmMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 2, 1)
)
_CiscoErmMIBGroups_ObjectIdentity = ObjectIdentity
ciscoErmMIBGroups = _CiscoErmMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 2, 2)
)

# Managed Objects groups

ciscoErmResOwnerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 2, 2, 1)
)
ciscoErmResOwnerGroup.setObjects(
      *(("CISCO-ERM-MIB", "cermResOwnerName"),
        ("CISCO-ERM-MIB", "cermResOwnerMeasurementUnit"),
        ("CISCO-ERM-MIB", "cermResOwnerThreshIsConfigurable"),
        ("CISCO-ERM-MIB", "cermResOwnerResUserCount"),
        ("CISCO-ERM-MIB", "cermResOwnerResGroupCount"),
        ("CISCO-ERM-MIB", "cermResOwnerSubTypeName"),
        ("CISCO-ERM-MIB", "cermResOwnerSubTypeUsagePct"),
        ("CISCO-ERM-MIB", "cermResOwnerSubTypeUsage"),
        ("CISCO-ERM-MIB", "cermResOwnerSubTypeMaxUsage"),
        ("CISCO-ERM-MIB", "cermResOwnerSubTypeGlobNotifSeverity"),
        ("CISCO-ERM-MIB", "cermResOwnerSubTypeRisingThresh"),
        ("CISCO-ERM-MIB", "cermResOwnerSubTypeRisingInterval"),
        ("CISCO-ERM-MIB", "cermResOwnerSubTypeFallingThresh"),
        ("CISCO-ERM-MIB", "cermResOwnerSubTypeFallingInterval"))
)
if mibBuilder.loadTexts:
    ciscoErmResOwnerGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoErmResOwnerGroup.setDescription("A collection of objects providing information relevant to resource owner entity in the ERM framework.")

ciscoErmResUserTypeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 2, 2, 2)
)
ciscoErmResUserTypeGroup.setObjects(
      *(("CISCO-ERM-MIB", "cermResUserTypeName"),
        ("CISCO-ERM-MIB", "cermResUserTypeResOwnerCount"),
        ("CISCO-ERM-MIB", "cermResUserTypeResUserCount"),
        ("CISCO-ERM-MIB", "cermResUserTypeResGroupCount"),
        ("CISCO-ERM-MIB", "cermResUserTypeResOwnerId"))
)
if mibBuilder.loadTexts:
    ciscoErmResUserTypeGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoErmResUserTypeGroup.setDescription("A collection of objects providing information relevant to resource user type entity in the ERM framework.")

ciscoErmResUserGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 2, 2, 3)
)
ciscoErmResUserGroup.setObjects(
      *(("CISCO-ERM-MIB", "cermResUserName"),
        ("CISCO-ERM-MIB", "cermResUserPriority"),
        ("CISCO-ERM-MIB", "cermResUserResGroupId"))
)
if mibBuilder.loadTexts:
    ciscoErmResUserGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoErmResUserGroup.setDescription("A collection of objects providing information relevant to resource user entity in the ERM framework.")

ciscoErmResGroupGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 2, 2, 4)
)
ciscoErmResGroupGroup.setObjects(
      *(("CISCO-ERM-MIB", "cermResGroupName"),
        ("CISCO-ERM-MIB", "cermResGroupUserInstanceCount"),
        ("CISCO-ERM-MIB", "cermResGroupResUserId"))
)
if mibBuilder.loadTexts:
    ciscoErmResGroupGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoErmResGroupGroup.setDescription("A collection of objects providing information relevant to resource group entity in the ERM framework.")

ciscoErmResOwnerResUserOrGroupRelationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 2, 2, 5)
)
ciscoErmResOwnerResUserOrGroupRelationGroup.setObjects(
      *(("CISCO-ERM-MIB", "cermResUserOrGroupFlag"),
        ("CISCO-ERM-MIB", "cermResUserOrGroupUsagePct"),
        ("CISCO-ERM-MIB", "cermResUserOrGroupUsage"),
        ("CISCO-ERM-MIB", "cermResUserOrGroupMaxUsage"),
        ("CISCO-ERM-MIB", "cermResUserOrGroupNotifSeverity"),
        ("CISCO-ERM-MIB", "cermResUserOrGroupGlobNotifSeverity"),
        ("CISCO-ERM-MIB", "cermResUserOrGroupThreshFlag"),
        ("CISCO-ERM-MIB", "cermResUserOrGroupRisingThresh"),
        ("CISCO-ERM-MIB", "cermResUserOrGroupRisingInterval"),
        ("CISCO-ERM-MIB", "cermResUserOrGroupFallingThresh"),
        ("CISCO-ERM-MIB", "cermResUserOrGroupFallingInterval"))
)
if mibBuilder.loadTexts:
    ciscoErmResOwnerResUserOrGroupRelationGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoErmResOwnerResUserOrGroupRelationGroup.setDescription("A collection of objects providing information relevant to resource owner sub-type <-> resource user/group relationship.")

ciscoErmResMonitorGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 2, 2, 6)
)
ciscoErmResMonitorGroup.setObjects(
      *(("CISCO-ERM-MIB", "cermResMonitorName"),
        ("CISCO-ERM-MIB", "cermResMonitorResPolicyName"),
        ("CISCO-ERM-MIB", "cermResMonitorPolicyName"))
)
if mibBuilder.loadTexts:
    ciscoErmResMonitorGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoErmResMonitorGroup.setDescription("A collection of objects providing information relevant to resource monitor entity in the ERM framework.")

ciscoErmPolicyConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 2, 2, 7)
)
ciscoErmPolicyConfigGroup.setObjects(
      *(("CISCO-ERM-MIB", "cermScalarsGlobalPolicyName"),
        ("CISCO-ERM-MIB", "cermPolicyIsGlobal"),
        ("CISCO-ERM-MIB", "cermPolicyUserTypeName"),
        ("CISCO-ERM-MIB", "cermPolicyLoggingEnabled"),
        ("CISCO-ERM-MIB", "cermPolicySnmpNotifEnabled"),
        ("CISCO-ERM-MIB", "cermPolicyStorageType"),
        ("CISCO-ERM-MIB", "cermPolicyRowStatus"),
        ("CISCO-ERM-MIB", "cermPolicyRisingThreshold"),
        ("CISCO-ERM-MIB", "cermPolicyRisingInterval"),
        ("CISCO-ERM-MIB", "cermPolicyFallingThreshold"),
        ("CISCO-ERM-MIB", "cermPolicyFallingInterval"),
        ("CISCO-ERM-MIB", "cermPolicyResOwnerThreshStorageType"),
        ("CISCO-ERM-MIB", "cermPolicyResOwnerThreshRowStatus"),
        ("CISCO-ERM-MIB", "cermPolicyApplyPolicyName"),
        ("CISCO-ERM-MIB", "cermPolicyApplyStorageType"),
        ("CISCO-ERM-MIB", "cermPolicyApplyRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoErmPolicyConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoErmPolicyConfigGroup.setDescription("A collection of objects providing the ability to configure a resource policy and applying the resource policy to a resource group or resource user.")

ciscoErmResGroupConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 2, 2, 8)
)
ciscoErmResGroupConfigGroup.setObjects(
      *(("CISCO-ERM-MIB", "cermConfigResGroupUserTypeName"),
        ("CISCO-ERM-MIB", "cermConfigResGroupStorageType"),
        ("CISCO-ERM-MIB", "cermConfigResGroupRowStatus"),
        ("CISCO-ERM-MIB", "cermConfigResGroupUserStorageType"),
        ("CISCO-ERM-MIB", "cermConfigResGroupUserRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoErmResGroupConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoErmResGroupConfigGroup.setDescription("A collection of objects providing the ability to configure a resource group.")

ciscoErmNotifControlObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 2, 2, 9)
)
ciscoErmNotifControlObjectsGroup.setObjects(
    ("CISCO-ERM-MIB", "cermNotifsEnabled")
)
if mibBuilder.loadTexts:
    ciscoErmNotifControlObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoErmNotifControlObjectsGroup.setDescription("A collection of notification control objects.")

ciscoErmNotifObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 2, 2, 10)
)
ciscoErmNotifObjectsGroup.setObjects(
      *(("CISCO-ERM-MIB", "cermNotifsThresholdSeverity"),
        ("CISCO-ERM-MIB", "cermNotifsThresholdIsUserGlob"),
        ("CISCO-ERM-MIB", "cermNotifsThresholdValue"),
        ("CISCO-ERM-MIB", "cermNotifsDirection"),
        ("CISCO-ERM-MIB", "cermNotifsPolicyName"))
)
if mibBuilder.loadTexts:
    ciscoErmNotifObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoErmNotifObjectsGroup.setDescription("A collection of notification related objects.")


# Notification objects

ciscoErmGlobalPolicyViolation = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 0, 1)
)
ciscoErmGlobalPolicyViolation.setObjects(
      *(("CISCO-ERM-MIB", "cermResOwnerName"),
        ("CISCO-ERM-MIB", "cermResOwnerSubTypeName"),
        ("CISCO-ERM-MIB", "cermNotifsThresholdSeverity"),
        ("CISCO-ERM-MIB", "cermNotifsThresholdValue"),
        ("CISCO-ERM-MIB", "cermNotifsDirection"),
        ("CISCO-ERM-MIB", "cermNotifsPolicyName"))
)
if mibBuilder.loadTexts:
    ciscoErmGlobalPolicyViolation.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoErmGlobalPolicyViolation.setDescription("This notification event will be generated whenever system global resource policy is violated i.e. total resource utilization exceeds the applied global threshold limit for any resource owner sub-type. Also, this notificatioin will be generated when resource utilization of the affected resource owner sub-type falls below the corresponding falling threshold value. The cermResOwnerName and cermResOwnerSubTypeName objects indicates the resource owner name and resource owner sub-type name for which an applied global threshold value got violated. The cermNotifsThresholdSeverity object indicates the configured threshold severity which got violated. This object contains value of the cermResOwnerSubTypeThreshSeverity corresponding to the global threshold configuration which got violated. The cermNotifsThresholdValue object indicates the configured threshold limit which got violated. This object contains value of either cermResOwnerSubTypeRisingThresh or cermResOwnerSubTypeFallingThresh based on the ERM notification direction indicated by the object cermNotifsDirection. If the cermNotifsDirection object value is 'up', the cermNotifsThresholdValue object would contain the value of the object cermResOwnerSubTypeRisingThresh. If the cermNotifsDirection object value is 'down', the cermNotifsThresholdValue object would contain the value of the object cermResOwnerSubTypeFallingThresh. The cermNotifsDirection object indicates whether it is an 'up' notification or a 'down' notification. The cermNotifsPolicyName object indicates name of the global resource policy which got violated. This object contains value of the cermPolicyName for the violated resource policy, in the cermConfigPolicyTable. If there is no associated resource policy name for the notification, then this object will contain zero-length string.")

ciscoErmLocalPolicyViolation = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 0, 2)
)
ciscoErmLocalPolicyViolation.setObjects(
      *(("CISCO-ERM-MIB", "cermResOwnerName"),
        ("CISCO-ERM-MIB", "cermResOwnerSubTypeName"),
        ("CISCO-ERM-MIB", "cermResUserTypeName"),
        ("CISCO-ERM-MIB", "cermResUserName"),
        ("CISCO-ERM-MIB", "cermResUserOrGroupThreshFlag"),
        ("CISCO-ERM-MIB", "cermNotifsThresholdIsUserGlob"),
        ("CISCO-ERM-MIB", "cermNotifsThresholdSeverity"),
        ("CISCO-ERM-MIB", "cermNotifsThresholdValue"),
        ("CISCO-ERM-MIB", "cermNotifsDirection"),
        ("CISCO-ERM-MIB", "cermNotifsPolicyName"))
)
if mibBuilder.loadTexts:
    ciscoErmLocalPolicyViolation.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoErmLocalPolicyViolation.setDescription("This notification event will be generated whenever a local resource policy is violated i.e. resource utilization exceeds the applied user local or per user global threshold limit for any resource owner sub-type <-> resource user relationship. The cermResOwnerName and cermResOwnerSubTypeName objects indicates the resource owner name and resource owner sub-type name for which an applied per user global or user local threshold value got violated. The cermResUserOrGroupThreshFlag object indicates whether the ERM notification is because of *resource user* threshold violation or *resource group* threshold violation. The cermNotifsThresholdIsUserGlob object indicates whether the notification belongs to Per User Global threshold violation or User Local threshold violation. This object contains the value of cermResUserOrGroupThreshIsUserGlob corresponding to the threshold configuration which got violated. The cermNotifsThresholdValue object indicates the configured threshold limit which got violated. This object contains value of either cermResUserOrGroupRisingThresh or cermResUserOrGroupFallingThresh based on the ERM notification direction indicated by the object cermNotifsDirection. For the 'up' notification, this object would contain value of the object cermResUserOrGroupRisingThresh. For the 'down' notification, it would contain value of the object cermResUserOrGroupFallingThresh. The cermNotifsThresholdSeverity object indicates the configured threshold severity which got violated. This object contains value of the object cermResUserOrGroupThreshSeverity corresponding to the resource owner sub-type and resource user relationship. The cermNotifsDirection object indicates whether it is an 'up' notification or a 'down' notification. The cermNotifsPolicyName object indicates name of the local resource policy which got violated. If there is no associated policy name for the notification, then this object will contain zero-length string.")


# Notifications groups

ciscoErmPolicyViolationNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 2, 2, 11)
)
ciscoErmPolicyViolationNotifGroup.setObjects(
      *(("CISCO-ERM-MIB", "ciscoErmGlobalPolicyViolation"),
        ("CISCO-ERM-MIB", "ciscoErmLocalPolicyViolation"))
)
if mibBuilder.loadTexts:
    ciscoErmPolicyViolationNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoErmPolicyViolationNotifGroup.setDescription("A collection of notifications relevant to policy violation.")


# Agent capabilities


# Module compliance

ciscoErmMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 510, 2, 1, 1)
)
ciscoErmMIBCompliance.setObjects(
      *(("CISCO-ERM-MIB", "ciscoErmResOwnerGroup"),
        ("CISCO-ERM-MIB", "ciscoErmResUserTypeGroup"),
        ("CISCO-ERM-MIB", "ciscoErmResUserGroup"),
        ("CISCO-ERM-MIB", "ciscoErmResGroupGroup"),
        ("CISCO-ERM-MIB", "ciscoErmResOwnerResUserOrGroupRelationGroup"),
        ("CISCO-ERM-MIB", "ciscoErmResMonitorGroup"),
        ("CISCO-ERM-MIB", "ciscoErmPolicyConfigGroup"),
        ("CISCO-ERM-MIB", "ciscoErmResGroupConfigGroup"),
        ("CISCO-ERM-MIB", "ciscoErmNotifObjectsGroup"),
        ("CISCO-ERM-MIB", "ciscoErmNotifControlObjectsGroup"),
        ("CISCO-ERM-MIB", "ciscoErmPolicyViolationNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoErmMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoErmMIBCompliance.setDescription("The compliance statement for the ERM MIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ERM-MIB",
    **{"CermSubEntityId": CermSubEntityId,
       "CermUserTypeId": CermUserTypeId,
       "CermUserTypeIdOrZero": CermUserTypeIdOrZero,
       "CermUserId": CermUserId,
       "CermUserIdOrZero": CermUserIdOrZero,
       "CermGroupId": CermGroupId,
       "CermOwnerId": CermOwnerId,
       "CermOwnerIdOrZero": CermOwnerIdOrZero,
       "CermMonitorId": CermMonitorId,
       "CermUserOrGroup": CermUserOrGroup,
       "CermResUsagePct": CermResUsagePct,
       "CermThreshold": CermThreshold,
       "CermThresholdOrZero": CermThresholdOrZero,
       "CermDampenInterval": CermDampenInterval,
       "CermThresholdSeverity": CermThresholdSeverity,
       "CermNotificationSeverity": CermNotificationSeverity,
       "CermNotificationDirection": CermNotificationDirection,
       "ciscoErmMIB": ciscoErmMIB,
       "ciscoErmMIBNotifs": ciscoErmMIBNotifs,
       "ciscoErmGlobalPolicyViolation": ciscoErmGlobalPolicyViolation,
       "ciscoErmLocalPolicyViolation": ciscoErmLocalPolicyViolation,
       "ciscoErmMIBObjects": ciscoErmMIBObjects,
       "cermScalars": cermScalars,
       "cermScalarsGlobalPolicyName": cermScalarsGlobalPolicyName,
       "cermStats": cermStats,
       "cermResOwnerTable": cermResOwnerTable,
       "cermResOwnerEntry": cermResOwnerEntry,
       "cermResOwnerSubEntityId": cermResOwnerSubEntityId,
       "cermResOwnerId": cermResOwnerId,
       "cermResOwnerName": cermResOwnerName,
       "cermResOwnerMeasurementUnit": cermResOwnerMeasurementUnit,
       "cermResOwnerThreshIsConfigurable": cermResOwnerThreshIsConfigurable,
       "cermResOwnerResUserCount": cermResOwnerResUserCount,
       "cermResOwnerResGroupCount": cermResOwnerResGroupCount,
       "cermResOwnerSubTypeTable": cermResOwnerSubTypeTable,
       "cermResOwnerSubTypeEntry": cermResOwnerSubTypeEntry,
       "cermResOwnerSubTypeId": cermResOwnerSubTypeId,
       "cermResOwnerSubTypeName": cermResOwnerSubTypeName,
       "cermResOwnerSubTypeUsagePct": cermResOwnerSubTypeUsagePct,
       "cermResOwnerSubTypeUsage": cermResOwnerSubTypeUsage,
       "cermResOwnerSubTypeMaxUsage": cermResOwnerSubTypeMaxUsage,
       "cermResOwnerSubTypeGlobNotifSeverity": cermResOwnerSubTypeGlobNotifSeverity,
       "cermResOwnerSubTypeThresholdTable": cermResOwnerSubTypeThresholdTable,
       "cermResOwnerSubTypeThresholdEntry": cermResOwnerSubTypeThresholdEntry,
       "cermResOwnerSubTypeThreshSeverity": cermResOwnerSubTypeThreshSeverity,
       "cermResOwnerSubTypeRisingThresh": cermResOwnerSubTypeRisingThresh,
       "cermResOwnerSubTypeRisingInterval": cermResOwnerSubTypeRisingInterval,
       "cermResOwnerSubTypeFallingThresh": cermResOwnerSubTypeFallingThresh,
       "cermResOwnerSubTypeFallingInterval": cermResOwnerSubTypeFallingInterval,
       "cermResUserTypeTable": cermResUserTypeTable,
       "cermResUserTypeEntry": cermResUserTypeEntry,
       "cermResUserTypeSubEntityId": cermResUserTypeSubEntityId,
       "cermResUserTypeId": cermResUserTypeId,
       "cermResUserTypeName": cermResUserTypeName,
       "cermResUserTypeResOwnerCount": cermResUserTypeResOwnerCount,
       "cermResUserTypeResUserCount": cermResUserTypeResUserCount,
       "cermResUserTypeResGroupCount": cermResUserTypeResGroupCount,
       "cermResUserTable": cermResUserTable,
       "cermResUserEntry": cermResUserEntry,
       "cermResUserId": cermResUserId,
       "cermResUserName": cermResUserName,
       "cermResUserPriority": cermResUserPriority,
       "cermResUserResGroupId": cermResUserResGroupId,
       "cermResGroupTable": cermResGroupTable,
       "cermResGroupEntry": cermResGroupEntry,
       "cermResGroupId": cermResGroupId,
       "cermResGroupName": cermResGroupName,
       "cermResGroupUserInstanceCount": cermResGroupUserInstanceCount,
       "cermResGroupResUserTable": cermResGroupResUserTable,
       "cermResGroupResUserEntry": cermResGroupResUserEntry,
       "cermResGroupResUserId": cermResGroupResUserId,
       "cermResOwnerResUserOrGroupTable": cermResOwnerResUserOrGroupTable,
       "cermResOwnerResUserOrGroupEntry": cermResOwnerResUserOrGroupEntry,
       "cermResOwnerResUserTypeId": cermResOwnerResUserTypeId,
       "cermResOwnerResUserOrGroupId": cermResOwnerResUserOrGroupId,
       "cermResUserOrGroupFlag": cermResUserOrGroupFlag,
       "cermResUserOrGroupUsagePct": cermResUserOrGroupUsagePct,
       "cermResUserOrGroupUsage": cermResUserOrGroupUsage,
       "cermResUserOrGroupMaxUsage": cermResUserOrGroupMaxUsage,
       "cermResUserOrGroupNotifSeverity": cermResUserOrGroupNotifSeverity,
       "cermResUserOrGroupGlobNotifSeverity": cermResUserOrGroupGlobNotifSeverity,
       "cermResOwnerResUserOrGroupThresholdTable": cermResOwnerResUserOrGroupThresholdTable,
       "cermResOwnerResUserOrGroupThresholdEntry": cermResOwnerResUserOrGroupThresholdEntry,
       "cermResUserOrGroupThreshIsUserGlob": cermResUserOrGroupThreshIsUserGlob,
       "cermResUserOrGroupThreshSeverity": cermResUserOrGroupThreshSeverity,
       "cermResUserOrGroupThreshFlag": cermResUserOrGroupThreshFlag,
       "cermResUserOrGroupRisingThresh": cermResUserOrGroupRisingThresh,
       "cermResUserOrGroupRisingInterval": cermResUserOrGroupRisingInterval,
       "cermResUserOrGroupFallingThresh": cermResUserOrGroupFallingThresh,
       "cermResUserOrGroupFallingInterval": cermResUserOrGroupFallingInterval,
       "cermResUserTypeResOwnerTable": cermResUserTypeResOwnerTable,
       "cermResUserTypeResOwnerEntry": cermResUserTypeResOwnerEntry,
       "cermResUserTypeResOwnerId": cermResUserTypeResOwnerId,
       "cermResMonitorTable": cermResMonitorTable,
       "cermResMonitorEntry": cermResMonitorEntry,
       "cermResMonitorSubEntityId": cermResMonitorSubEntityId,
       "cermResMonitorId": cermResMonitorId,
       "cermResMonitorName": cermResMonitorName,
       "cermResMonitorResOwnerResUserTable": cermResMonitorResOwnerResUserTable,
       "cermResMonitorResOwnerResUserEntry": cermResMonitorResOwnerResUserEntry,
       "cermResMonitorResOwnerId": cermResMonitorResOwnerId,
       "cermResMonitorResUserTypeId": cermResMonitorResUserTypeId,
       "cermResMonitorResUserId": cermResMonitorResUserId,
       "cermResMonitorResPolicyName": cermResMonitorResPolicyName,
       "cermResMonitorPolicyTable": cermResMonitorPolicyTable,
       "cermResMonitorPolicyEntry": cermResMonitorPolicyEntry,
       "cermResMonitorPolicyName": cermResMonitorPolicyName,
       "cermConfig": cermConfig,
       "cermConfigPolicyTable": cermConfigPolicyTable,
       "cermConfigPolicyEntry": cermConfigPolicyEntry,
       "cermPolicyName": cermPolicyName,
       "cermPolicyIsGlobal": cermPolicyIsGlobal,
       "cermPolicyUserTypeName": cermPolicyUserTypeName,
       "cermPolicyLoggingEnabled": cermPolicyLoggingEnabled,
       "cermPolicySnmpNotifEnabled": cermPolicySnmpNotifEnabled,
       "cermPolicyStorageType": cermPolicyStorageType,
       "cermPolicyRowStatus": cermPolicyRowStatus,
       "cermConfigPolicyResOwnerThreshTable": cermConfigPolicyResOwnerThreshTable,
       "cermConfigPolicyResOwnerThreshEntry": cermConfigPolicyResOwnerThreshEntry,
       "cermPolicyPhysicalIndex": cermPolicyPhysicalIndex,
       "cermPolicyResOwnerSubEntityId": cermPolicyResOwnerSubEntityId,
       "cermPolicyResOwnerId": cermPolicyResOwnerId,
       "cermPolicyResOwnerSubTypeId": cermPolicyResOwnerSubTypeId,
       "cermPolicyIsUserGlobal": cermPolicyIsUserGlobal,
       "cermPolicyThresholdSeverity": cermPolicyThresholdSeverity,
       "cermPolicyRisingThreshold": cermPolicyRisingThreshold,
       "cermPolicyRisingInterval": cermPolicyRisingInterval,
       "cermPolicyFallingThreshold": cermPolicyFallingThreshold,
       "cermPolicyFallingInterval": cermPolicyFallingInterval,
       "cermPolicyResOwnerThreshStorageType": cermPolicyResOwnerThreshStorageType,
       "cermPolicyResOwnerThreshRowStatus": cermPolicyResOwnerThreshRowStatus,
       "cermConfigResGroupTable": cermConfigResGroupTable,
       "cermConfigResGroupEntry": cermConfigResGroupEntry,
       "cermConfigResGroupName": cermConfigResGroupName,
       "cermConfigResGroupUserTypeName": cermConfigResGroupUserTypeName,
       "cermConfigResGroupStorageType": cermConfigResGroupStorageType,
       "cermConfigResGroupRowStatus": cermConfigResGroupRowStatus,
       "cermConfigResGroupUserTable": cermConfigResGroupUserTable,
       "cermConfigResGroupUserEntry": cermConfigResGroupUserEntry,
       "cermConfigResGroupUserName": cermConfigResGroupUserName,
       "cermConfigResGroupUserStorageType": cermConfigResGroupUserStorageType,
       "cermConfigResGroupUserRowStatus": cermConfigResGroupUserRowStatus,
       "cermConfigPolicyApplyTable": cermConfigPolicyApplyTable,
       "cermConfigPolicyApplyEntry": cermConfigPolicyApplyEntry,
       "cermPolicyApplyUserOrGroupName": cermPolicyApplyUserOrGroupName,
       "cermPolicyApplyUserOrGroupFlag": cermPolicyApplyUserOrGroupFlag,
       "cermPolicyApplyPolicyName": cermPolicyApplyPolicyName,
       "cermPolicyApplyStorageType": cermPolicyApplyStorageType,
       "cermPolicyApplyRowStatus": cermPolicyApplyRowStatus,
       "cermNotifObjects": cermNotifObjects,
       "cermNotifsThresholdSeverity": cermNotifsThresholdSeverity,
       "cermNotifsThresholdIsUserGlob": cermNotifsThresholdIsUserGlob,
       "cermNotifsThresholdValue": cermNotifsThresholdValue,
       "cermNotifsDirection": cermNotifsDirection,
       "cermNotifsPolicyName": cermNotifsPolicyName,
       "cermNotifControlObjects": cermNotifControlObjects,
       "cermNotifsEnabled": cermNotifsEnabled,
       "ciscoErmMIBConform": ciscoErmMIBConform,
       "ciscoErmMIBCompliances": ciscoErmMIBCompliances,
       "ciscoErmMIBCompliance": ciscoErmMIBCompliance,
       "ciscoErmMIBGroups": ciscoErmMIBGroups,
       "ciscoErmResOwnerGroup": ciscoErmResOwnerGroup,
       "ciscoErmResUserTypeGroup": ciscoErmResUserTypeGroup,
       "ciscoErmResUserGroup": ciscoErmResUserGroup,
       "ciscoErmResGroupGroup": ciscoErmResGroupGroup,
       "ciscoErmResOwnerResUserOrGroupRelationGroup": ciscoErmResOwnerResUserOrGroupRelationGroup,
       "ciscoErmResMonitorGroup": ciscoErmResMonitorGroup,
       "ciscoErmPolicyConfigGroup": ciscoErmPolicyConfigGroup,
       "ciscoErmResGroupConfigGroup": ciscoErmResGroupConfigGroup,
       "ciscoErmNotifControlObjectsGroup": ciscoErmNotifControlObjectsGroup,
       "ciscoErmNotifObjectsGroup": ciscoErmNotifObjectsGroup,
       "ciscoErmPolicyViolationNotifGroup": ciscoErmPolicyViolationNotifGroup}
)
