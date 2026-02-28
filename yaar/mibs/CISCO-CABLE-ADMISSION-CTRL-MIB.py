# SNMP MIB module (CISCO-CABLE-ADMISSION-CTRL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CABLE-ADMISSION-CTRL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:07:40 2026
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

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

(InterfaceIndexOrZero,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero",
    "ifIndex")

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
 TimeStamp,
 TruthValue,
 VariablePointer) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue",
    "VariablePointer")


# MODULE-IDENTITY

ciscoCableAdmCtrlMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 450)
)
if mibBuilder.loadTexts:
    ciscoCableAdmCtrlMIB.setRevisions(
        ("2006-10-25 00:00",
         "2005-05-04 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCableAdmCtrlMIB.setLastUpdated("200610250000Z")
if mibBuilder.loadTexts:
    ciscoCableAdmCtrlMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCableAdmCtrlMIB.setContactInfo(" Cisco Systems Customer Service Postal: Cisco Systems 170 West Tasman Drive San Jose, CA 95134 U.S.A. Phone: +1 800 553-NETS E-mail: cs-ubr@cisco.com")
if mibBuilder.loadTexts:
    ciscoCableAdmCtrlMIB.setDescription("This MIB module defines the managed objects enabling the management of Cable Modem Termination System (CMTS) admission control. CMTS admission control refers to the rules that the CMTS will follow when allocating resources such as CPU, memory or bandwidth with respect to monitored events. The monitored events include: 1. Dynamic service flow creation requests Dynamic service flow allows on-demand reservation on Layer 2 bandwidth resources. CMTS can provide special QoS to the cable modem dynamically for the duration of a voice call or video session which provides a more efficient use of the available bandwidth. 2. Resource requests during cable modem (CM) registration. CMTS resources are required during CM registration. CMTS resources will be checked when it receives a CM registration request. The resources being monitored include: 1. The CMTS CPU and memory utilization data and thresholds setting on the physical entity, like main processor or linecard when a monitoring event happens. 2. The upstream (US) channel bandwidth utilization based on scheduling types or service classes. 3. The downstream (DS) channel bandwidth utilization based on voice or data.")


# Types definitions


# TEXTUAL-CONVENTIONS



class Percent(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )

    if mibBuilder.loadTexts:
        description = "An integer that is in the range of a percent value."


class NonZeroPercent(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )

    if mibBuilder.loadTexts:
        description = "An integer that is in the range of a non-zero percent value."


class TenthPercent(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000),
    )

    if mibBuilder.loadTexts:
        description = "An integer that is in the range of tenths of a percent value."


class CcacSchedulingType(TextualConvention, Integer32):
    status = "deprecated"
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
        *(("undefined", 1),
          ("bestEffort", 2),
          ("nonRealTimePollingService", 3),
          ("realTimePollingService", 4),
          ("unsolictedGrantServiceWithAD", 5),
          ("unsolictedGrantService", 6))
    )

    if mibBuilder.loadTexts:
        description = "This type is deprecated because all the objects of this type have been deprecated. The scheduling service provided by a CMTS for an upstream service flow. If the parameter is omitted from an upstream QOS Parameter Set, this object takes the value of bestEffort (2). This parameter must be reported as undefined (1) for downstream QOS Parameter Sets."


class CcacApplicationBucketType(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 64),
    )

    if mibBuilder.loadTexts:
        description = "A unique value, greater than zero, for each application bucket being defined for uniquely identifying application types for cable admission control feature."


class QoSServiceClassNameOrNull(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 15),
    )

    if mibBuilder.loadTexts:
        description = "A null string or a string that represents QoS service class name."
    if mibBuilder.loadTexts:
        reference = "SP-RFIv1.1-I05-000714, Appendix C.2.2.3.4"


class CcacMonitoredEvent(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("dynamicSvcFlow", 0),
          ("cmRegistration", 1))
    )
    if mibBuilder.loadTexts:
        description = "The types of event being monitored by CMTS admission control. 'dynamicSvcFlow' : Dynamic service flow allows on-demand reservation on Layer 2 bandwidth resources. 'cmRegistration' : CM sends registration request to CMTS."
    if mibBuilder.loadTexts:
        reference = "SP-RFIv1.1-I05-000714, Appendix C.2.2.3.3 SP-RFIv2.0-IO2-020617, Section 11.2."


class CcacSysRscMonitoredType(TextualConvention, Integer32):
    status = "current"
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
        *(("cpu5Sec", 1),
          ("cpu1Min", 2),
          ("procMem", 3),
          ("ioMem", 4),
          ("totalMem", 5))
    )

    if mibBuilder.loadTexts:
        description = "The type of system resource being monitored by the CMTS admission control. 'cpu5Sec' : The overall CPU busy percentage in the last 5 seconds period. 'cpu1Min' : The overall CPU busy percentage in the last 1 minute period. 'procMem' : The percentage of process memory which is in 'ioMem' : The percentage of I/O memory which is in used. used. 'totalMem' : The percentage of memory which is in used by I/O memory and process memory."


class CcacDSTrafficMonitoredType(TextualConvention, Integer32):
    status = "deprecated"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("voice", 1),
          ("data", 2))
    )

    if mibBuilder.loadTexts:
        description = "The downstream traffic type being monitored by the CMTS admission control. 'voice' : The downstream voice traffic. 'data' : The downstream data traffic."


# MIB Managed Objects in the order of their OIDs

_CiscoCableAdmCtrlMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCableAdmCtrlMIBNotifs = _CiscoCableAdmCtrlMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 0)
)
_CiscoCableAdmCtrlMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCableAdmCtrlMIBObjects = _CiscoCableAdmCtrlMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1)
)
_CcacObjects_ObjectIdentity = ObjectIdentity
ccacObjects = _CcacObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 1)
)


class _CcacNotifyEnable_Type(TruthValue):
    """Custom type ccacNotifyEnable based on TruthValue"""
    defaultValue = 2


_CcacNotifyEnable_Type.__name__ = "TruthValue"
_CcacNotifyEnable_Object = MibScalar
ccacNotifyEnable = _CcacNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 1, 1),
    _CcacNotifyEnable_Type()
)
ccacNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccacNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    ccacNotifyEnable.setDescription("This object controls generation of notifications in the MIB. When the object is 'true', the agent will generate notification defined by this MIB. When the object is 'false', the agent will not generate notification defined by this MIB.")


class _CcacEventMonitoring_Type(CcacMonitoredEvent):
    """Custom type ccacEventMonitoring based on CcacMonitoredEvent"""
    defaultBinValue = "0"


_CcacEventMonitoring_Type.__name__ = "CcacMonitoredEvent"
_CcacEventMonitoring_Object = MibScalar
ccacEventMonitoring = _CcacEventMonitoring_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 1, 2),
    _CcacEventMonitoring_Type()
)
ccacEventMonitoring.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccacEventMonitoring.setStatus("current")
if mibBuilder.loadTexts:
    ccacEventMonitoring.setDescription("This object specifies the events being monitored by the CMTS admission control.")
_CcacConfigObjects_ObjectIdentity = ObjectIdentity
ccacConfigObjects = _CcacConfigObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2)
)
_CcacSysRscConfigTable_Object = MibTable
ccacSysRscConfigTable = _CcacSysRscConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ccacSysRscConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    ccacSysRscConfigTable.setDescription("This table abstracts a sparse matrix of system resource utilization thresholds to be monitored by Cable Admission Control. The entPhysicalIndex uniquely identifies the physical entity with a set of system resource utilization thresholds being associated. The ccacSysRscConfigResourceType identifies the system resource to be monitored. The physical entities, for example, processors or linecards, are being expanded upon, and the expansion entails zero or more sets of system resource utilization thresholds. The agent creates/destroys/modifies an entry whenever the local console affects this configuration. The management application may create/destroy/modify an entry. When an entry is created and ccacSysRscConfigStatus is equal to 'active', CMTS monitors the system resources based on the configurable thresholds, minor, major and critical for different monitoring system resources type and the main processor or a linecard.")
_CcacSysRscConfigEntry_Object = MibTableRow
ccacSysRscConfigEntry = _CcacSysRscConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 1, 1)
)
ccacSysRscConfigEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacSysRscConfigResourceType"),
)
if mibBuilder.loadTexts:
    ccacSysRscConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccacSysRscConfigEntry.setDescription("Each entry defines a set of configurable thresholds, for each monitoring system resources type and the main processor or a linecard.")
_CcacSysRscConfigResourceType_Type = CcacSysRscMonitoredType
_CcacSysRscConfigResourceType_Object = MibTableColumn
ccacSysRscConfigResourceType = _CcacSysRscConfigResourceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 1, 1, 1),
    _CcacSysRscConfigResourceType_Type()
)
ccacSysRscConfigResourceType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccacSysRscConfigResourceType.setStatus("current")
if mibBuilder.loadTexts:
    ccacSysRscConfigResourceType.setDescription("This object specifies the type of system resource being monitored.")
_CcacSysRscConfigStatus_Type = RowStatus
_CcacSysRscConfigStatus_Object = MibTableColumn
ccacSysRscConfigStatus = _CcacSysRscConfigStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 1, 1, 2),
    _CcacSysRscConfigStatus_Type()
)
ccacSysRscConfigStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacSysRscConfigStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccacSysRscConfigStatus.setDescription("This object facilitates the creation, modification, and destruction of a conceptual row in this table.")
_CcacSysRscConfigMinorThreshold_Type = NonZeroPercent
_CcacSysRscConfigMinorThreshold_Object = MibTableColumn
ccacSysRscConfigMinorThreshold = _CcacSysRscConfigMinorThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 1, 1, 3),
    _CcacSysRscConfigMinorThreshold_Type()
)
ccacSysRscConfigMinorThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacSysRscConfigMinorThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ccacSysRscConfigMinorThreshold.setDescription("This object specifies minor threshold related to the utilization of the resource being monitored.")
_CcacSysRscConfigMajorThreshold_Type = NonZeroPercent
_CcacSysRscConfigMajorThreshold_Object = MibTableColumn
ccacSysRscConfigMajorThreshold = _CcacSysRscConfigMajorThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 1, 1, 4),
    _CcacSysRscConfigMajorThreshold_Type()
)
ccacSysRscConfigMajorThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacSysRscConfigMajorThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ccacSysRscConfigMajorThreshold.setDescription("This object specifies major threshold related to the utilization of the resource being monitored. The major threshold must be greater than minor threshold.")
_CcacSysRscConfigCritThreshold_Type = NonZeroPercent
_CcacSysRscConfigCritThreshold_Object = MibTableColumn
ccacSysRscConfigCritThreshold = _CcacSysRscConfigCritThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 1, 1, 5),
    _CcacSysRscConfigCritThreshold_Type()
)
ccacSysRscConfigCritThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacSysRscConfigCritThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ccacSysRscConfigCritThreshold.setDescription("This object specifies critical threshold related to the utilization of the resource being monitored. The critical threshold must be greater than major threshold. The CMTS will reject requests corresponding to monitored events if the monitored system resource exceeds the critical threshold.")
_CcacUsConfigTable_Object = MibTable
ccacUsConfigTable = _CcacUsConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 2)
)
if mibBuilder.loadTexts:
    ccacUsConfigTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacUsConfigTable.setDescription("This table is deprecated by ccacUsConfigRevTable. This table abstracts a sparse matrix of upstream channel utilization thresholds to be monitored by Cable Admission Control. The ifIndex uniquely identifies all upstream channels, upstream channels associated with an interface or an upstream channel with a set of upstream channel utilization thresholds being associated. The ccacUsConfigSchedType identifies the scheduling type to be monitored. The ccacUsConfigServiceClassName identifies the cable service class to be monitored. The agent creates/destroys/modifies an entry whenever the local console affects this configuration. The management application may create/destroy/modify an entry. When an entry is created and ccacUsConfigStatus is equal to 'active', CMTS monitors the upstream channel bandwidth utilization based on the configurable thresholds, minor, major and exclusive percentage, for different scheduling type or service class for an upstream channel.")
_CcacUsConfigEntry_Object = MibTableRow
ccacUsConfigEntry = _CcacUsConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 2, 1)
)
ccacUsConfigEntry.setIndexNames(
    (0, "CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsConfigIfIndex"),
    (0, "CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsConfigSchedType"),
    (0, "CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsConfigServiceClassName"),
)
if mibBuilder.loadTexts:
    ccacUsConfigEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacUsConfigEntry.setDescription("Each entry defines a set of configurable thresholds and parameters for each monitored scheduling service for an upstream channel. Scheduling service can be specified by a scheduling type or QoS Service class name. A set of thresholds applied by cable admission control in the process of monitoring upstream channel bandwidth. The following classes of upstream policies can be configured: 1. Global An entry with a ccacUsConfigIfIndex of '0' identifies a global policy. 2. Per Interface An entry with a ccacUsConfigIfIndex with an ifType of 'docsCableMaclayer' identifies an interface policy. Interface level thresholds supersedes global level thresholds. 3. Per Upstream Channel An entry with a ccacUsConfigIfIndex with an ifType of 'docsCableUpstream' identifies an upstream channel policy. Upstream level thresholds supersedes both global and interface level thresholds.")
_CcacUsConfigIfIndex_Type = InterfaceIndexOrZero
_CcacUsConfigIfIndex_Object = MibTableColumn
ccacUsConfigIfIndex = _CcacUsConfigIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 2, 1, 1),
    _CcacUsConfigIfIndex_Type()
)
ccacUsConfigIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccacUsConfigIfIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacUsConfigIfIndex.setDescription("The object identities the interface to which the upstream channel thresholds applies: 1. If '0', then the policy applies to all upstream channels being monitored. 2. If the corresponding ifType is 'docsCableMacLayer', then the policy applies to all upstream channels being carried by the physical interface. 3. If the corresponding ifType is 'docsCableUpstream', then the policy applies to that upstream channel.")
_CcacUsConfigSchedType_Type = CcacSchedulingType
_CcacUsConfigSchedType_Object = MibTableColumn
ccacUsConfigSchedType = _CcacUsConfigSchedType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 2, 1, 2),
    _CcacUsConfigSchedType_Type()
)
ccacUsConfigSchedType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccacUsConfigSchedType.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacUsConfigSchedType.setReference("SP-RFIv1.1-I05-000714, Appendix C.2.2.6.2")
if mibBuilder.loadTexts:
    ccacUsConfigSchedType.setDescription("This object specifies the scheduling type used in classifying an upstream channel. When the service class name is specified the value of this object is equal to 'undefined'.")
_CcacUsConfigServiceClassName_Type = QoSServiceClassNameOrNull
_CcacUsConfigServiceClassName_Object = MibTableColumn
ccacUsConfigServiceClassName = _CcacUsConfigServiceClassName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 2, 1, 3),
    _CcacUsConfigServiceClassName_Type()
)
ccacUsConfigServiceClassName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccacUsConfigServiceClassName.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacUsConfigServiceClassName.setReference("SP-RFIv1.1-I05-000714, Appendix C.2.2.3.4")
if mibBuilder.loadTexts:
    ccacUsConfigServiceClassName.setDescription("This object specifies the QoS service class name. Service class name is a null string when scheduling type is specified.")
_CcacUsConfigStatus_Type = RowStatus
_CcacUsConfigStatus_Object = MibTableColumn
ccacUsConfigStatus = _CcacUsConfigStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 2, 1, 4),
    _CcacUsConfigStatus_Type()
)
ccacUsConfigStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacUsConfigStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacUsConfigStatus.setDescription("This object facilitates the creation, modification, or deletion of a conceptual row in this table.")
_CcacUsConfigMinorThreshold_Type = NonZeroPercent
_CcacUsConfigMinorThreshold_Object = MibTableColumn
ccacUsConfigMinorThreshold = _CcacUsConfigMinorThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 2, 1, 5),
    _CcacUsConfigMinorThreshold_Type()
)
ccacUsConfigMinorThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacUsConfigMinorThreshold.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacUsConfigMinorThreshold.setDescription("This object specifies the minor threshold related to the utilization of upstream bandwidth.")
_CcacUsConfigMajorThreshold_Type = NonZeroPercent
_CcacUsConfigMajorThreshold_Object = MibTableColumn
ccacUsConfigMajorThreshold = _CcacUsConfigMajorThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 2, 1, 6),
    _CcacUsConfigMajorThreshold_Type()
)
ccacUsConfigMajorThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacUsConfigMajorThreshold.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacUsConfigMajorThreshold.setDescription("This object specifies the major threshold related to the utilization of upstream bandwidth. The major threshold must be greater than minor threshold.")
_CcacUsConfigExclusivePercent_Type = NonZeroPercent
_CcacUsConfigExclusivePercent_Object = MibTableColumn
ccacUsConfigExclusivePercent = _CcacUsConfigExclusivePercent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 2, 1, 7),
    _CcacUsConfigExclusivePercent_Type()
)
ccacUsConfigExclusivePercent.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacUsConfigExclusivePercent.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacUsConfigExclusivePercent.setDescription("This object specifies the reserved bandwidth exclusively related to the utilization of upstream bandwidth. The exclusive percent must be greater than major threshold. The sum of exclusive percent for all different scheduling services on this upstream channel cannot be greater than '100'.")
_CcacUsConfigNonExclusivePercent_Type = Percent
_CcacUsConfigNonExclusivePercent_Object = MibTableColumn
ccacUsConfigNonExclusivePercent = _CcacUsConfigNonExclusivePercent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 2, 1, 8),
    _CcacUsConfigNonExclusivePercent_Type()
)
ccacUsConfigNonExclusivePercent.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacUsConfigNonExclusivePercent.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacUsConfigNonExclusivePercent.setDescription("This object specifies the percentage of bandwidth, over and above the exclusive share, which can be used by scheduling service after the exclusive bandwidth has been used up. Since the bandwidth is non-exclusive, it has the potential to be shared by other classes depending on the configuration. The sum of exclusive and non-exclusive percent in the same entry cannot be greater than '100'.")
_CcacDsConfigTable_Object = MibTable
ccacDsConfigTable = _CcacDsConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 3)
)
if mibBuilder.loadTexts:
    ccacDsConfigTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacDsConfigTable.setDescription("This table is deprecated by ccacDsConfigRevTable. This table abstracts a sparse matrix of downstream channel utilization thresholds to be monitored by Cable Admission Control. The ifIndex uniquely identifies all downstream channels, or a downstream channel with a set of upstream channel utilization thresholds being associated. The ccacDsConfigTrafficType identifies the downstream traffic type to be monitored. The agent creates/destroys/modifies an entry whenever the local console affects this configuration. The management application may create/destroy/modify an entry. When an entry is created and ccacDsConfigStatus is equal to 'active', CMTS monitors the downstream bandwidth utilization based on the configurable thresholds, minor, major and exclusive percentage, for different traffic type for a downstream.")
_CcacDsConfigEntry_Object = MibTableRow
ccacDsConfigEntry = _CcacDsConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 3, 1)
)
ccacDsConfigEntry.setIndexNames(
    (0, "CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsConfigIfIndex"),
    (0, "CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsConfigTrafficType"),
)
if mibBuilder.loadTexts:
    ccacDsConfigEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacDsConfigEntry.setDescription("Each entry defines a set of configurable thresholds and parameters for each monitoring traffic type for a downstream. A set of thresholds applied by cable admission control in the process of monitoring downstream bandwidth. The following classes of downstream policy can be configured: 1. Global An entry with a ccacDsConfigIfIndex of '0' identifies a global policy. 2. Per Downstream Channel An entry with a ccacDsConfigIfIndex with an ifType of 'docsCableDownstream' identifies a downstream channel policy. Downstream level thresholds supersedes global level thresholds.")
_CcacDsConfigIfIndex_Type = InterfaceIndexOrZero
_CcacDsConfigIfIndex_Object = MibTableColumn
ccacDsConfigIfIndex = _CcacDsConfigIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 3, 1, 1),
    _CcacDsConfigIfIndex_Type()
)
ccacDsConfigIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccacDsConfigIfIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacDsConfigIfIndex.setDescription("The object identities the interface to which the downstream thresholds applies: 1. If '0', then the policy applies to all downstream channels being monitored. 2. If the corresponding ifType is 'docsCableDownstream', then the policy applies to that downstream.")
_CcacDsConfigTrafficType_Type = CcacDSTrafficMonitoredType
_CcacDsConfigTrafficType_Object = MibTableColumn
ccacDsConfigTrafficType = _CcacDsConfigTrafficType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 3, 1, 2),
    _CcacDsConfigTrafficType_Type()
)
ccacDsConfigTrafficType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccacDsConfigTrafficType.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacDsConfigTrafficType.setDescription("This object specifies the traffic type for which this policy applies.")
_CcacDsConfigStatus_Type = RowStatus
_CcacDsConfigStatus_Object = MibTableColumn
ccacDsConfigStatus = _CcacDsConfigStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 3, 1, 3),
    _CcacDsConfigStatus_Type()
)
ccacDsConfigStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacDsConfigStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacDsConfigStatus.setDescription("This object facilitates the creation, modification, or deletion of a conceptual row in this table.")
_CcacDsConfigMinorThreshold_Type = NonZeroPercent
_CcacDsConfigMinorThreshold_Object = MibTableColumn
ccacDsConfigMinorThreshold = _CcacDsConfigMinorThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 3, 1, 4),
    _CcacDsConfigMinorThreshold_Type()
)
ccacDsConfigMinorThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacDsConfigMinorThreshold.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacDsConfigMinorThreshold.setDescription("This object specifies the minor threshold related to the utilization of downstream bandwidth.")
_CcacDsConfigMajorThreshold_Type = NonZeroPercent
_CcacDsConfigMajorThreshold_Object = MibTableColumn
ccacDsConfigMajorThreshold = _CcacDsConfigMajorThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 3, 1, 5),
    _CcacDsConfigMajorThreshold_Type()
)
ccacDsConfigMajorThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacDsConfigMajorThreshold.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacDsConfigMajorThreshold.setDescription("This object specifies the major threshold related to the utilization of downstream bandwidth. The major threshold must be greater than minor threshold.")
_CcacDsConfigExclusivePercent_Type = NonZeroPercent
_CcacDsConfigExclusivePercent_Object = MibTableColumn
ccacDsConfigExclusivePercent = _CcacDsConfigExclusivePercent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 3, 1, 6),
    _CcacDsConfigExclusivePercent_Type()
)
ccacDsConfigExclusivePercent.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacDsConfigExclusivePercent.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacDsConfigExclusivePercent.setDescription("This object specifies the reserved bandwidth exclusively related to the utilization of downstream bandwidth. The exclusive percent must be greater than major threshold. The sum of exclusive percent for all different traffic type on this downstream cannot be greater than '100'.")
_CcacDsConfigNonExclusivePercent_Type = Percent
_CcacDsConfigNonExclusivePercent_Object = MibTableColumn
ccacDsConfigNonExclusivePercent = _CcacDsConfigNonExclusivePercent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 3, 1, 7),
    _CcacDsConfigNonExclusivePercent_Type()
)
ccacDsConfigNonExclusivePercent.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacDsConfigNonExclusivePercent.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacDsConfigNonExclusivePercent.setDescription("This object specifies the percentage of bandwidth, over and above the exclusive share, which can be used by this traffic type after the exclusive bandwidth has been used up. Since the bandwidth is non-exclusive, it can be used by other traffic type as specified. The sum of exclusive and non-exclusive percent in the same entry cannot be greater than '100'.")
_CcacUsConfigRevTable_Object = MibTable
ccacUsConfigRevTable = _CcacUsConfigRevTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 4)
)
if mibBuilder.loadTexts:
    ccacUsConfigRevTable.setStatus("current")
if mibBuilder.loadTexts:
    ccacUsConfigRevTable.setDescription("This table abstracts a sparse matrix of upstream channel utilization thresholds to be monitored by Cable Admission Control. The ifIndex uniquely identifies all upstream channels, upstream channels associated with an interface or an upstream channel with a set of upstream channel utilization thresholds being associated. The ccacUsConfigRevAppBucketIndex identifies the application bucket number being configured. The agent creates/destroys/modifies an entry whenever the local console affects this configuration. The management application may create/destroy/modify an entry. When an entry is created and ccacUsConfigRevStatus is equal to 'active', CMTS monitors the upstream channel bandwidth utilization based on the configurable thresholds, minor, major and exclusive percentage, for different scheduling type or service class for an upstream channel.")
_CcacUsConfigRevEntry_Object = MibTableRow
ccacUsConfigRevEntry = _CcacUsConfigRevEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 4, 1)
)
ccacUsConfigRevEntry.setIndexNames(
    (0, "CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsConfigRevIfIndex"),
    (0, "CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsConfigRevAppBucketIndex"),
)
if mibBuilder.loadTexts:
    ccacUsConfigRevEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccacUsConfigRevEntry.setDescription("Each entry defines a set of configurable thresholds and parameters for each monitored scheduling service for an upstream channel. A set of thresholds applied by cable admission control in the process of monitoring upstream channel bandwidth. The following classes of upstream policies can be configured: 1. Global An entry with a ccacUsConfigRevIfIndex of '0' identifies a global policy. 2. Per Interface An entry with a ccacUsConfigRevIfIndex with an ifType of 'docsCableMaclayer' identifies an interface policy. Interface level thresholds supersedes global level thresholds. 3. Per Upstream Channel An entry with a ccacUsConfigRevIfIndex with an ifType of 'docsCableUpstream' identifies an upstream channel policy. Upstream level thresholds supersedes both global and interface level thresholds.")
_CcacUsConfigRevIfIndex_Type = InterfaceIndexOrZero
_CcacUsConfigRevIfIndex_Object = MibTableColumn
ccacUsConfigRevIfIndex = _CcacUsConfigRevIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 4, 1, 1),
    _CcacUsConfigRevIfIndex_Type()
)
ccacUsConfigRevIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccacUsConfigRevIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccacUsConfigRevIfIndex.setDescription("The object identities the interface to which the upstream channel thresholds applies: 1. If '0', then the policy applies to all upstream channels being monitored. 2. If the corresponding ifType is 'docsCableMacLayer', then the policy applies to all upstream channels being carried by the physical interface. 3. If the corresponding ifType is 'docsCableUpstream', then the policy applies to that upstream channel.")
_CcacUsConfigRevAppBucketIndex_Type = CcacApplicationBucketType
_CcacUsConfigRevAppBucketIndex_Object = MibTableColumn
ccacUsConfigRevAppBucketIndex = _CcacUsConfigRevAppBucketIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 4, 1, 2),
    _CcacUsConfigRevAppBucketIndex_Type()
)
ccacUsConfigRevAppBucketIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccacUsConfigRevAppBucketIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccacUsConfigRevAppBucketIndex.setDescription("This object identifies the application bucket number in defining the parameters for bandwidth management.")


class _CcacUsConfigRevAppBucketName_Type(SnmpAdminString):
    """Custom type ccacUsConfigRevAppBucketName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CcacUsConfigRevAppBucketName_Type.__name__ = "SnmpAdminString"
_CcacUsConfigRevAppBucketName_Object = MibTableColumn
ccacUsConfigRevAppBucketName = _CcacUsConfigRevAppBucketName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 4, 1, 3),
    _CcacUsConfigRevAppBucketName_Type()
)
ccacUsConfigRevAppBucketName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacUsConfigRevAppBucketName.setStatus("current")
if mibBuilder.loadTexts:
    ccacUsConfigRevAppBucketName.setDescription("This object specifies the application bucket name. Application name can be used to label each application bucket and give descriptive information on the type of application. Application bucket name may be a null string if it is not defined.")
_CcacUsConfigRevMinorThreshold_Type = NonZeroPercent
_CcacUsConfigRevMinorThreshold_Object = MibTableColumn
ccacUsConfigRevMinorThreshold = _CcacUsConfigRevMinorThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 4, 1, 4),
    _CcacUsConfigRevMinorThreshold_Type()
)
ccacUsConfigRevMinorThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacUsConfigRevMinorThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ccacUsConfigRevMinorThreshold.setDescription("This object specifies the minor threshold related to the utilization of upstream bandwidth.")
_CcacUsConfigRevMajorThreshold_Type = NonZeroPercent
_CcacUsConfigRevMajorThreshold_Object = MibTableColumn
ccacUsConfigRevMajorThreshold = _CcacUsConfigRevMajorThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 4, 1, 5),
    _CcacUsConfigRevMajorThreshold_Type()
)
ccacUsConfigRevMajorThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacUsConfigRevMajorThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ccacUsConfigRevMajorThreshold.setDescription("This object specifies the major threshold related to the utilization of upstream bandwidth. The major threshold must be greater than minor threshold.")
_CcacUsConfigRevExclusivePercent_Type = NonZeroPercent
_CcacUsConfigRevExclusivePercent_Object = MibTableColumn
ccacUsConfigRevExclusivePercent = _CcacUsConfigRevExclusivePercent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 4, 1, 6),
    _CcacUsConfigRevExclusivePercent_Type()
)
ccacUsConfigRevExclusivePercent.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacUsConfigRevExclusivePercent.setStatus("current")
if mibBuilder.loadTexts:
    ccacUsConfigRevExclusivePercent.setDescription("This object specifies the reserved bandwidth exclusively related to the utilization of upstream bandwidth. The exclusive percent must be greater than major threshold. The sum of exclusive percent for all different scheduling services on this upstream channel cannot be greater than '100'.")
_CcacUsConfigRevNonExclusivePercent_Type = Percent
_CcacUsConfigRevNonExclusivePercent_Object = MibTableColumn
ccacUsConfigRevNonExclusivePercent = _CcacUsConfigRevNonExclusivePercent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 4, 1, 7),
    _CcacUsConfigRevNonExclusivePercent_Type()
)
ccacUsConfigRevNonExclusivePercent.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacUsConfigRevNonExclusivePercent.setStatus("current")
if mibBuilder.loadTexts:
    ccacUsConfigRevNonExclusivePercent.setDescription("This object specifies the percentage of bandwidth, over and above the exclusive share, which can be used by scheduling service after the exclusive bandwidth has been used up. Since the bandwidth is non-exclusive, it has the potential to be shared by other classes depending on the configuration. The sum of exclusive and non-exclusive percent in the same entry cannot be greater than '100'.")


class _CcacUsConfigRevStorageType_Type(StorageType):
    """Custom type ccacUsConfigRevStorageType based on StorageType"""
    defaultValue = 3


_CcacUsConfigRevStorageType_Type.__name__ = "StorageType"
_CcacUsConfigRevStorageType_Object = MibTableColumn
ccacUsConfigRevStorageType = _CcacUsConfigRevStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 4, 1, 8),
    _CcacUsConfigRevStorageType_Type()
)
ccacUsConfigRevStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacUsConfigRevStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ccacUsConfigRevStorageType.setDescription("The storage type for this conceptual row. If the value of this object is 'volatile', then this entry only exists in RAM and the this row would be lost on system reload. If the value of this object is 'nonVolatile' then this entry has been saved to NVRAM and will persist across system reload.")
_CcacUsConfigRevStatus_Type = RowStatus
_CcacUsConfigRevStatus_Object = MibTableColumn
ccacUsConfigRevStatus = _CcacUsConfigRevStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 4, 1, 9),
    _CcacUsConfigRevStatus_Type()
)
ccacUsConfigRevStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacUsConfigRevStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccacUsConfigRevStatus.setDescription("This object facilitates the creation, modification, or deletion of a conceptual row in this table. For row creation, ccacUsConfigRevMinorThreshold, ccacUsConfigRevMajorThreshold, ccacUsConfigRevExclusivePercen and ccacUsConfigRevNonExclusivePercent are mandatory.")
_CcacDsConfigRevTable_Object = MibTable
ccacDsConfigRevTable = _CcacDsConfigRevTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 5)
)
if mibBuilder.loadTexts:
    ccacDsConfigRevTable.setStatus("current")
if mibBuilder.loadTexts:
    ccacDsConfigRevTable.setDescription("This table abstracts a sparse matrix of downstream channel utilization thresholds to be monitored by Cable Admission Control. The ifIndex uniquely identifies all downstream channels, or a downstream channel with a set of upstream channel utilization thresholds being associated. The ccacDsConfigRevAppBucketIndex identifies the application bucket number being configured. The agent creates/destroys/modifies an entry whenever the local console affects this configuration. The management application may create/destroy/modify an entry. When an entry is created and ccacDsConfigRevStatus is equal to 'active', CMTS monitors the downstream bandwidth utilization based on the configurable thresholds, minor, major and exclusive percentage, for different traffic type for a downstream.")
_CcacDsConfigRevEntry_Object = MibTableRow
ccacDsConfigRevEntry = _CcacDsConfigRevEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 5, 1)
)
ccacDsConfigRevEntry.setIndexNames(
    (0, "CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsConfigRevIfIndex"),
    (0, "CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsConfigRevAppBucketIndex"),
)
if mibBuilder.loadTexts:
    ccacDsConfigRevEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccacDsConfigRevEntry.setDescription("Each entry defines a set of configurable thresholds and parameters for each monitoring traffic type for a downstream. A set of thresholds applied by cable admission control in the process of monitoring downstream bandwidth. The following classes of downstream policy can be configured: 1. Global An entry with a ccacDsConfigRevIfIndex of '0' identifies a global policy. 2. Per Downstream Channel An entry with a ccacDsConfigRevIfIndex with an ifType of 'docsCableDownstream' identifies a downstream channel policy. Downstream level thresholds supersedes global level thresholds.")
_CcacDsConfigRevIfIndex_Type = InterfaceIndexOrZero
_CcacDsConfigRevIfIndex_Object = MibTableColumn
ccacDsConfigRevIfIndex = _CcacDsConfigRevIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 5, 1, 1),
    _CcacDsConfigRevIfIndex_Type()
)
ccacDsConfigRevIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccacDsConfigRevIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccacDsConfigRevIfIndex.setDescription("The object identities the interface to which the downstream thresholds applies: 1. If '0', then the policy applies to all downstream channels being monitored. 2. If the corresponding ifType is 'docsCableDownstream', then the policy applies to that downstream.")
_CcacDsConfigRevAppBucketIndex_Type = CcacApplicationBucketType
_CcacDsConfigRevAppBucketIndex_Object = MibTableColumn
ccacDsConfigRevAppBucketIndex = _CcacDsConfigRevAppBucketIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 5, 1, 2),
    _CcacDsConfigRevAppBucketIndex_Type()
)
ccacDsConfigRevAppBucketIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccacDsConfigRevAppBucketIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccacDsConfigRevAppBucketIndex.setDescription("This object identifies the application bucket number in defining the parameters for policy applies.")


class _CcacDsConfigRevAppBucketName_Type(SnmpAdminString):
    """Custom type ccacDsConfigRevAppBucketName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CcacDsConfigRevAppBucketName_Type.__name__ = "SnmpAdminString"
_CcacDsConfigRevAppBucketName_Object = MibTableColumn
ccacDsConfigRevAppBucketName = _CcacDsConfigRevAppBucketName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 5, 1, 3),
    _CcacDsConfigRevAppBucketName_Type()
)
ccacDsConfigRevAppBucketName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacDsConfigRevAppBucketName.setStatus("current")
if mibBuilder.loadTexts:
    ccacDsConfigRevAppBucketName.setDescription("This object identifies the application bucket name corresponding to the application bucket number. Application bucket name can be used to label each application bucket and give descriptive information on the type of application. Application bucket name may be a null string if it is not defined.")
_CcacDsConfigRevMinorThreshold_Type = NonZeroPercent
_CcacDsConfigRevMinorThreshold_Object = MibTableColumn
ccacDsConfigRevMinorThreshold = _CcacDsConfigRevMinorThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 5, 1, 4),
    _CcacDsConfigRevMinorThreshold_Type()
)
ccacDsConfigRevMinorThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacDsConfigRevMinorThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ccacDsConfigRevMinorThreshold.setDescription("This object specifies the minor threshold related to the utilization of downstream bandwidth.")
_CcacDsConfigRevMajorThreshold_Type = NonZeroPercent
_CcacDsConfigRevMajorThreshold_Object = MibTableColumn
ccacDsConfigRevMajorThreshold = _CcacDsConfigRevMajorThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 5, 1, 5),
    _CcacDsConfigRevMajorThreshold_Type()
)
ccacDsConfigRevMajorThreshold.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacDsConfigRevMajorThreshold.setStatus("current")
if mibBuilder.loadTexts:
    ccacDsConfigRevMajorThreshold.setDescription("This object specifies the major threshold related to the utilization of downstream bandwidth. The major threshold must be greater than minor threshold.")
_CcacDsConfigRevExclusivePercent_Type = NonZeroPercent
_CcacDsConfigRevExclusivePercent_Object = MibTableColumn
ccacDsConfigRevExclusivePercent = _CcacDsConfigRevExclusivePercent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 5, 1, 6),
    _CcacDsConfigRevExclusivePercent_Type()
)
ccacDsConfigRevExclusivePercent.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacDsConfigRevExclusivePercent.setStatus("current")
if mibBuilder.loadTexts:
    ccacDsConfigRevExclusivePercent.setDescription("This object specifies the reserved bandwidth exclusively related to the utilization of downstream bandwidth. The exclusive percent must be greater than major threshold. The sum of exclusive percent for all different traffic type on this downstream cannot be greater than '100'.")
_CcacDsConfigRevNonExclusivePercent_Type = Percent
_CcacDsConfigRevNonExclusivePercent_Object = MibTableColumn
ccacDsConfigRevNonExclusivePercent = _CcacDsConfigRevNonExclusivePercent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 5, 1, 7),
    _CcacDsConfigRevNonExclusivePercent_Type()
)
ccacDsConfigRevNonExclusivePercent.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacDsConfigRevNonExclusivePercent.setStatus("current")
if mibBuilder.loadTexts:
    ccacDsConfigRevNonExclusivePercent.setDescription("This object specifies the percentage of bandwidth, over and above the exclusive share, which can be used by this traffic type after the exclusive bandwidth has been used up. Since the bandwidth is non-exclusive, it can be used by other traffic type as specified. The sum of exclusive and non-exclusive percent in the same entry cannot be greater than '100'.")


class _CcacDsConfigRevStorageType_Type(StorageType):
    """Custom type ccacDsConfigRevStorageType based on StorageType"""
    defaultValue = 3


_CcacDsConfigRevStorageType_Type.__name__ = "StorageType"
_CcacDsConfigRevStorageType_Object = MibTableColumn
ccacDsConfigRevStorageType = _CcacDsConfigRevStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 5, 1, 8),
    _CcacDsConfigRevStorageType_Type()
)
ccacDsConfigRevStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacDsConfigRevStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ccacDsConfigRevStorageType.setDescription("The storage type for this conceptual row. If the value of this object is 'volatile', then this entry only exists in RAM and the this row would be lost on system reload. If the value of this object is 'nonVolatile' then this entry has been saved to NVRAM and will persist across system reload.")
_CcacDsConfigRevStatus_Type = RowStatus
_CcacDsConfigRevStatus_Object = MibTableColumn
ccacDsConfigRevStatus = _CcacDsConfigRevStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 2, 5, 1, 9),
    _CcacDsConfigRevStatus_Type()
)
ccacDsConfigRevStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccacDsConfigRevStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccacDsConfigRevStatus.setDescription("This object facilitates the creation, modification, or deletion of a conceptual row in this table. For row creation, ccacUsConfigRevMinorThreshold, ccacUsConfigRevMajorThreshold, ccacUsConfigRevExclusivePercent and ccacUsConfigRevNonExclusivePercent are mandatory.")
_CcacStatObjects_ObjectIdentity = ObjectIdentity
ccacStatObjects = _CcacStatObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3)
)
_CcacSysRscTable_Object = MibTable
ccacSysRscTable = _CcacSysRscTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ccacSysRscTable.setStatus("current")
if mibBuilder.loadTexts:
    ccacSysRscTable.setDescription("This table contains statistical data relating to system resource utilization for all configured physical entities and resource types.")
_CcacSysRscEntry_Object = MibTableRow
ccacSysRscEntry = _CcacSysRscEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 1, 1)
)
ccacSysRscEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacSysRscType"),
)
if mibBuilder.loadTexts:
    ccacSysRscEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccacSysRscEntry.setDescription("Each entry contains objects that support monitoring of statistical data based on system resources utilization for a physical entity.")
_CcacSysRscType_Type = CcacSysRscMonitoredType
_CcacSysRscType_Object = MibTableColumn
ccacSysRscType = _CcacSysRscType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 1, 1, 1),
    _CcacSysRscType_Type()
)
ccacSysRscType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccacSysRscType.setStatus("current")
if mibBuilder.loadTexts:
    ccacSysRscType.setDescription("This object indicates the type of system resource being monitored.")
_CcacSysRscUtilization_Type = Percent
_CcacSysRscUtilization_Object = MibTableColumn
ccacSysRscUtilization = _CcacSysRscUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 1, 1, 2),
    _CcacSysRscUtilization_Type()
)
ccacSysRscUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacSysRscUtilization.setStatus("current")
if mibBuilder.loadTexts:
    ccacSysRscUtilization.setDescription("This object indicates the utilization of the system resource on the physical entity.")
_CcacSysRscMinorCrosses_Type = Counter32
_CcacSysRscMinorCrosses_Object = MibTableColumn
ccacSysRscMinorCrosses = _CcacSysRscMinorCrosses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 1, 1, 3),
    _CcacSysRscMinorCrosses_Type()
)
ccacSysRscMinorCrosses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacSysRscMinorCrosses.setStatus("current")
if mibBuilder.loadTexts:
    ccacSysRscMinorCrosses.setDescription("This object indicates the number of times system resource utilization on the physical entity has crossed minor threshold specified by ccacSysRscConfigMinorThreshold.")
_CcacSysRscMajorCrosses_Type = Counter32
_CcacSysRscMajorCrosses_Object = MibTableColumn
ccacSysRscMajorCrosses = _CcacSysRscMajorCrosses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 1, 1, 4),
    _CcacSysRscMajorCrosses_Type()
)
ccacSysRscMajorCrosses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacSysRscMajorCrosses.setStatus("current")
if mibBuilder.loadTexts:
    ccacSysRscMajorCrosses.setDescription("This object indicates the number of times system resource utilization on the physical entity has crossed major threshold specified by ccacSysRscConfigMajorThreshold.")
_CcacSysRscCriticalCrosses_Type = Counter32
_CcacSysRscCriticalCrosses_Object = MibTableColumn
ccacSysRscCriticalCrosses = _CcacSysRscCriticalCrosses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 1, 1, 5),
    _CcacSysRscCriticalCrosses_Type()
)
ccacSysRscCriticalCrosses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacSysRscCriticalCrosses.setStatus("current")
if mibBuilder.loadTexts:
    ccacSysRscCriticalCrosses.setDescription("This object indicates the number of times system resource utilization on the physical entity has crossed critical threshold specified by ccacSysRscConfigCritThreshold.")
_CcacSysRscCountersDscTime_Type = TimeStamp
_CcacSysRscCountersDscTime_Object = MibTableColumn
ccacSysRscCountersDscTime = _CcacSysRscCountersDscTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 1, 1, 6),
    _CcacSysRscCountersDscTime_Type()
)
ccacSysRscCountersDscTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacSysRscCountersDscTime.setStatus("current")
if mibBuilder.loadTexts:
    ccacSysRscCountersDscTime.setDescription("The value of sysUpTime on the most recent occasion at which all counters suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains the creation time of the corresponding counters.")
_CcacUsTable_Object = MibTable
ccacUsTable = _CcacUsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 2)
)
if mibBuilder.loadTexts:
    ccacUsTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacUsTable.setDescription("This table is deprecated by ccacUsRevTable. This table contains statistical data relating to an upstream channel bandwidth utilization for every monitored upstream channel. There will be an entry in this table for each scheduling service per upstream channel being monitored.")
_CcacUsEntry_Object = MibTableRow
ccacUsEntry = _CcacUsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 2, 1)
)
ccacUsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsSchedType"),
    (0, "CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsServiceClassName"),
)
if mibBuilder.loadTexts:
    ccacUsEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacUsEntry.setDescription("Each entry contains statistical data relating to an upstream channel bandwidth utilization, for a scheduling service and upstream channel.")
_CcacUsSchedType_Type = CcacSchedulingType
_CcacUsSchedType_Object = MibTableColumn
ccacUsSchedType = _CcacUsSchedType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 2, 1, 1),
    _CcacUsSchedType_Type()
)
ccacUsSchedType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccacUsSchedType.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacUsSchedType.setReference("SP-RFIv1.1-I05-000714, Appendix C.2.2.6.2")
if mibBuilder.loadTexts:
    ccacUsSchedType.setDescription("This object indicates the scheduling type of an upstream channel. When the service class name is referred the value of this object is equal to 'undefined'.")
_CcacUsServiceClassName_Type = QoSServiceClassNameOrNull
_CcacUsServiceClassName_Object = MibTableColumn
ccacUsServiceClassName = _CcacUsServiceClassName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 2, 1, 2),
    _CcacUsServiceClassName_Type()
)
ccacUsServiceClassName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccacUsServiceClassName.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacUsServiceClassName.setReference("SP-RFIv1.1-I05-000714, Appendix C.2.2.3.4")
if mibBuilder.loadTexts:
    ccacUsServiceClassName.setDescription("This object indicates the QoS service class name. Service class name is a null string when scheduling type is referred.")
_CcacUsUtilization_Type = Percent
_CcacUsUtilization_Object = MibTableColumn
ccacUsUtilization = _CcacUsUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 2, 1, 3),
    _CcacUsUtilization_Type()
)
ccacUsUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacUsUtilization.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacUsUtilization.setDescription("This object indicates the upstream channel bandwidth utilized by the scheduling service.")
_CcacUsMinorCrosses_Type = Counter32
_CcacUsMinorCrosses_Object = MibTableColumn
ccacUsMinorCrosses = _CcacUsMinorCrosses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 2, 1, 4),
    _CcacUsMinorCrosses_Type()
)
ccacUsMinorCrosses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacUsMinorCrosses.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacUsMinorCrosses.setDescription("The value of the statistic during the last sampling period. This object indicates the number of times upstream channel bandwidth utilization has crossed minor threshold specified by ccacUsConfigMinorThreshold.")
_CcacUsMajorCrosses_Type = Counter32
_CcacUsMajorCrosses_Object = MibTableColumn
ccacUsMajorCrosses = _CcacUsMajorCrosses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 2, 1, 5),
    _CcacUsMajorCrosses_Type()
)
ccacUsMajorCrosses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacUsMajorCrosses.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacUsMajorCrosses.setDescription("This object indicates the number of times upstream channel bandwidth utilization has crossed major threshold specified by ccacUsConfigMajorThreshold.")
_CcacUsExclusiveCrosses_Type = Counter32
_CcacUsExclusiveCrosses_Object = MibTableColumn
ccacUsExclusiveCrosses = _CcacUsExclusiveCrosses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 2, 1, 6),
    _CcacUsExclusiveCrosses_Type()
)
ccacUsExclusiveCrosses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacUsExclusiveCrosses.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacUsExclusiveCrosses.setDescription("This object indicates the number of times upstream channel bandwidth utilization has crossed exclusive percentage specified by ccacUsConfigExclusivePercent.")
_CcacUsCountersDscTime_Type = TimeStamp
_CcacUsCountersDscTime_Object = MibTableColumn
ccacUsCountersDscTime = _CcacUsCountersDscTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 2, 1, 7),
    _CcacUsCountersDscTime_Type()
)
ccacUsCountersDscTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacUsCountersDscTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacUsCountersDscTime.setDescription("The value of sysUpTime on the most recent occasion at which all counters suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains the creation time of the corresponding counters.")
_CcacDsTable_Object = MibTable
ccacDsTable = _CcacDsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 3)
)
if mibBuilder.loadTexts:
    ccacDsTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacDsTable.setDescription("This table is deprecated by ccacDsRevTable. This table contains the statistical data relating to downstream bandwidth utilization for every monitored downstream. There will be an entry in this table for each traffic type per downstream being monitored.")
_CcacDsEntry_Object = MibTableRow
ccacDsEntry = _CcacDsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 3, 1)
)
ccacDsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsTrafficType"),
)
if mibBuilder.loadTexts:
    ccacDsEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacDsEntry.setDescription("Each entry contains statistical data on the bandwidth utilization, per traffic type and downstream.")
_CcacDsTrafficType_Type = CcacDSTrafficMonitoredType
_CcacDsTrafficType_Object = MibTableColumn
ccacDsTrafficType = _CcacDsTrafficType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 3, 1, 1),
    _CcacDsTrafficType_Type()
)
ccacDsTrafficType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccacDsTrafficType.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacDsTrafficType.setDescription("This object indicates the traffic type used in classifying a downstream.")
_CcacDsUtilization_Type = Percent
_CcacDsUtilization_Object = MibTableColumn
ccacDsUtilization = _CcacDsUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 3, 1, 2),
    _CcacDsUtilization_Type()
)
ccacDsUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacDsUtilization.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacDsUtilization.setDescription("This object indicates the downstream bandwidth utilization for the traffic type on the downstream.")
_CcacDsMinorCrosses_Type = Counter32
_CcacDsMinorCrosses_Object = MibTableColumn
ccacDsMinorCrosses = _CcacDsMinorCrosses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 3, 1, 3),
    _CcacDsMinorCrosses_Type()
)
ccacDsMinorCrosses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacDsMinorCrosses.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacDsMinorCrosses.setDescription("This object indicates the number of times the minor downstream bandwidth threshold, ccacDsConfigMinorThreshold, is crossed.")
_CcacDsMajorCrosses_Type = Counter32
_CcacDsMajorCrosses_Object = MibTableColumn
ccacDsMajorCrosses = _CcacDsMajorCrosses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 3, 1, 4),
    _CcacDsMajorCrosses_Type()
)
ccacDsMajorCrosses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacDsMajorCrosses.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacDsMajorCrosses.setDescription("This object indicates the number of times the major downstream bandwidth threshold, ccacDsConfigMajorThreshold, is crossed.")
_CcacDsExclusiveCrosses_Type = Counter32
_CcacDsExclusiveCrosses_Object = MibTableColumn
ccacDsExclusiveCrosses = _CcacDsExclusiveCrosses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 3, 1, 5),
    _CcacDsExclusiveCrosses_Type()
)
ccacDsExclusiveCrosses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacDsExclusiveCrosses.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacDsExclusiveCrosses.setDescription("This object indicates the number of times the exclusive percentage, ccacDsConfigExclusivePercent, is crossed.")
_CcacDsCountersDscTime_Type = TimeStamp
_CcacDsCountersDscTime_Object = MibTableColumn
ccacDsCountersDscTime = _CcacDsCountersDscTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 3, 1, 6),
    _CcacDsCountersDscTime_Type()
)
ccacDsCountersDscTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacDsCountersDscTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccacDsCountersDscTime.setDescription("The value of sysUpTime on the most recent occasion at which all counters suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains the creation time of the corresponding counters.")
_CcacUsRevTable_Object = MibTable
ccacUsRevTable = _CcacUsRevTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 4)
)
if mibBuilder.loadTexts:
    ccacUsRevTable.setStatus("current")
if mibBuilder.loadTexts:
    ccacUsRevTable.setDescription("This table contains statistical data related to upstream channel bandwidth utilization for every monitored upstream channel and application bucket. For every upstream channel that is being monitored, if an application bucket has been configured in ccacUsConfigRevTable for that upstream channel, there will be one entry in this table.")
_CcacUsRevEntry_Object = MibTableRow
ccacUsRevEntry = _CcacUsRevEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 4, 1)
)
ccacUsRevEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsRevAppBucketIndex"),
)
if mibBuilder.loadTexts:
    ccacUsRevEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccacUsRevEntry.setDescription("Each entry contains statistical data on the bandwidth utilization of a upstream channel with a specific application bucket number.")
_CcacUsRevAppBucketIndex_Type = CcacApplicationBucketType
_CcacUsRevAppBucketIndex_Object = MibTableColumn
ccacUsRevAppBucketIndex = _CcacUsRevAppBucketIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 4, 1, 1),
    _CcacUsRevAppBucketIndex_Type()
)
ccacUsRevAppBucketIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccacUsRevAppBucketIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccacUsRevAppBucketIndex.setDescription("This object identifies the application bucket number that is being monitored.")
_CcacUsRevUtilization_Type = TenthPercent
_CcacUsRevUtilization_Object = MibTableColumn
ccacUsRevUtilization = _CcacUsRevUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 4, 1, 2),
    _CcacUsRevUtilization_Type()
)
ccacUsRevUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacUsRevUtilization.setStatus("current")
if mibBuilder.loadTexts:
    ccacUsRevUtilization.setDescription("This object indicates the upstream channel bandwidth utilized by the scheduling service.")
_CcacUsRevMinorCrosses_Type = Counter32
_CcacUsRevMinorCrosses_Object = MibTableColumn
ccacUsRevMinorCrosses = _CcacUsRevMinorCrosses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 4, 1, 3),
    _CcacUsRevMinorCrosses_Type()
)
ccacUsRevMinorCrosses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacUsRevMinorCrosses.setStatus("current")
if mibBuilder.loadTexts:
    ccacUsRevMinorCrosses.setDescription("This object indicates the number of times upstream channel bandwidth utilization has crossed minor threshold specified by ccacUsConfigRevMinorThreshold.")
_CcacUsRevMajorCrosses_Type = Counter32
_CcacUsRevMajorCrosses_Object = MibTableColumn
ccacUsRevMajorCrosses = _CcacUsRevMajorCrosses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 4, 1, 4),
    _CcacUsRevMajorCrosses_Type()
)
ccacUsRevMajorCrosses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacUsRevMajorCrosses.setStatus("current")
if mibBuilder.loadTexts:
    ccacUsRevMajorCrosses.setDescription("This object indicates the number of times upstream channel bandwidth utilization has crossed major threshold specified by ccacUsConfigRevMajorThreshold.")
_CcacUsRevExclusiveCrosses_Type = Counter32
_CcacUsRevExclusiveCrosses_Object = MibTableColumn
ccacUsRevExclusiveCrosses = _CcacUsRevExclusiveCrosses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 4, 1, 5),
    _CcacUsRevExclusiveCrosses_Type()
)
ccacUsRevExclusiveCrosses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacUsRevExclusiveCrosses.setStatus("current")
if mibBuilder.loadTexts:
    ccacUsRevExclusiveCrosses.setDescription("This object indicates the number of times upstream channel bandwidth utilization has crossed exclusive percentage specified by ccacUsConfigRevExclusivePercent.")
_CcacUsRevCountersDscTime_Type = TimeStamp
_CcacUsRevCountersDscTime_Object = MibTableColumn
ccacUsRevCountersDscTime = _CcacUsRevCountersDscTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 4, 1, 6),
    _CcacUsRevCountersDscTime_Type()
)
ccacUsRevCountersDscTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacUsRevCountersDscTime.setStatus("current")
if mibBuilder.loadTexts:
    ccacUsRevCountersDscTime.setDescription("The value of sysUpTime on the most recent occasion at which all counters suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains the creation time of the corresponding counters.")
_CcacDsRevTable_Object = MibTable
ccacDsRevTable = _CcacDsRevTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 5)
)
if mibBuilder.loadTexts:
    ccacDsRevTable.setStatus("current")
if mibBuilder.loadTexts:
    ccacDsRevTable.setDescription("This table contains the statistical data related to downstream bandwidth utilization for every monitored downstream channel and application bucket. For every downstream channel that is being monitored, if an application bucket has been configured in ccacDsConfigRevTable for that downstream channel, there will be one entry in this table.")
_CcacDsRevEntry_Object = MibTableRow
ccacDsRevEntry = _CcacDsRevEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 5, 1)
)
ccacDsRevEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsRevAppBucketIndex"),
)
if mibBuilder.loadTexts:
    ccacDsRevEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccacDsRevEntry.setDescription("Each entry contains statistical data on the bandwidth utilization of a downstream channel with a specific application bucket number.")
_CcacDsRevAppBucketIndex_Type = CcacApplicationBucketType
_CcacDsRevAppBucketIndex_Object = MibTableColumn
ccacDsRevAppBucketIndex = _CcacDsRevAppBucketIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 5, 1, 1),
    _CcacDsRevAppBucketIndex_Type()
)
ccacDsRevAppBucketIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccacDsRevAppBucketIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccacDsRevAppBucketIndex.setDescription("This object identifies the application bucket number that is being monitored.")
_CcacDsRevUtilization_Type = TenthPercent
_CcacDsRevUtilization_Object = MibTableColumn
ccacDsRevUtilization = _CcacDsRevUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 5, 1, 2),
    _CcacDsRevUtilization_Type()
)
ccacDsRevUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacDsRevUtilization.setStatus("current")
if mibBuilder.loadTexts:
    ccacDsRevUtilization.setDescription("This object indicates the downstream bandwidth utilization.")
_CcacDsRevMinorCrosses_Type = Counter32
_CcacDsRevMinorCrosses_Object = MibTableColumn
ccacDsRevMinorCrosses = _CcacDsRevMinorCrosses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 5, 1, 3),
    _CcacDsRevMinorCrosses_Type()
)
ccacDsRevMinorCrosses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacDsRevMinorCrosses.setStatus("current")
if mibBuilder.loadTexts:
    ccacDsRevMinorCrosses.setDescription("This object indicates the number of times the minor downstream bandwidth threshold, ccacDsConfigRevMinorThreshold, is crossed.")
_CcacDsRevMajorCrosses_Type = Counter32
_CcacDsRevMajorCrosses_Object = MibTableColumn
ccacDsRevMajorCrosses = _CcacDsRevMajorCrosses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 5, 1, 4),
    _CcacDsRevMajorCrosses_Type()
)
ccacDsRevMajorCrosses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacDsRevMajorCrosses.setStatus("current")
if mibBuilder.loadTexts:
    ccacDsRevMajorCrosses.setDescription("This object indicates the number of times the major downstream bandwidth threshold, ccacDsConfigRevMajorThreshold, is crossed.")
_CcacDsRevExclusiveCrosses_Type = Counter32
_CcacDsRevExclusiveCrosses_Object = MibTableColumn
ccacDsRevExclusiveCrosses = _CcacDsRevExclusiveCrosses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 5, 1, 5),
    _CcacDsRevExclusiveCrosses_Type()
)
ccacDsRevExclusiveCrosses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacDsRevExclusiveCrosses.setStatus("current")
if mibBuilder.loadTexts:
    ccacDsRevExclusiveCrosses.setDescription("This object indicates the number of times the exclusive percentage, ccacDsConfigRevExclusivePercent, is crossed.")
_CcacDsRevCountersDscTime_Type = TimeStamp
_CcacDsRevCountersDscTime_Object = MibTableColumn
ccacDsRevCountersDscTime = _CcacDsRevCountersDscTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 3, 5, 1, 6),
    _CcacDsRevCountersDscTime_Type()
)
ccacDsRevCountersDscTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacDsRevCountersDscTime.setStatus("current")
if mibBuilder.loadTexts:
    ccacDsRevCountersDscTime.setDescription("The value of sysUpTime on the most recent occasion at which all counters suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains the creation time of the corresponding counters.")
_CcacEventHistory_ObjectIdentity = ObjectIdentity
ccacEventHistory = _CcacEventHistory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 4)
)


class _CcacEventHistTableSize_Type(Unsigned32):
    """Custom type ccacEventHistTableSize based on Unsigned32"""
    defaultValue = 10


_CcacEventHistTableSize_Type.__name__ = "Unsigned32"
_CcacEventHistTableSize_Object = MibScalar
ccacEventHistTableSize = _CcacEventHistTableSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 4, 1),
    _CcacEventHistTableSize_Type()
)
ccacEventHistTableSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccacEventHistTableSize.setStatus("current")
if mibBuilder.loadTexts:
    ccacEventHistTableSize.setDescription("This object specifies the number of entries that the ccacEventHistTable can contain. When the capacity of the ccacEventHistTable has reached the value specified by this object, then the agent deletes the oldest entity in order to accommodate the new entry. A value of '0' prevents any history from being retained.")
_CcacEventHistLastIndex_Type = Unsigned32
_CcacEventHistLastIndex_Object = MibScalar
ccacEventHistLastIndex = _CcacEventHistLastIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 4, 2),
    _CcacEventHistLastIndex_Type()
)
ccacEventHistLastIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacEventHistLastIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccacEventHistLastIndex.setDescription("This object specifies the value of the ccacEventHistIndex object corresponding to the last entry added to the table by the agent. If the management client uses the notifications defined by this module, then it can poll this object to determine whether it has missed a notification sent by the agent.")
_CcacEventHistoryTable_Object = MibTable
ccacEventHistoryTable = _CcacEventHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 4, 3)
)
if mibBuilder.loadTexts:
    ccacEventHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    ccacEventHistoryTable.setDescription("This table contains a history of the monitored event in which the configured threshold is crossed. The number of most recent notifications will be saved based on the table size.")
_CcacEventHistoryEntry_Object = MibTableRow
ccacEventHistoryEntry = _CcacEventHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 4, 3, 1)
)
ccacEventHistoryEntry.setIndexNames(
    (0, "CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacEventHistoryIndex"),
)
if mibBuilder.loadTexts:
    ccacEventHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccacEventHistoryEntry.setDescription("The data corresponding to a monitored event in which the configured threshold is crossed.")
_CcacEventHistoryIndex_Type = Unsigned32
_CcacEventHistoryIndex_Object = MibTableColumn
ccacEventHistoryIndex = _CcacEventHistoryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 4, 3, 1, 1),
    _CcacEventHistoryIndex_Type()
)
ccacEventHistoryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccacEventHistoryIndex.setStatus("current")
if mibBuilder.loadTexts:
    ccacEventHistoryIndex.setDescription("An integer value uniquely identifying the entry in the table. The value of this object starts at '1' and monotonically increases for each condition transition monitored by the agent. If the value of this object is '4294967295', the agent will reset it to '1' upon monitoring the next condition transition.")
_CcacEventThreshObjectInstance_Type = VariablePointer
_CcacEventThreshObjectInstance_Object = MibTableColumn
ccacEventThreshObjectInstance = _CcacEventThreshObjectInstance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 4, 3, 1, 2),
    _CcacEventThreshObjectInstance_Type()
)
ccacEventThreshObjectInstance.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacEventThreshObjectInstance.setStatus("current")
if mibBuilder.loadTexts:
    ccacEventThreshObjectInstance.setDescription("The object specifies the instance identifier of a threshold object which was crossed.")
_CcacEventTypeChecked_Type = CcacMonitoredEvent
_CcacEventTypeChecked_Object = MibTableColumn
ccacEventTypeChecked = _CcacEventTypeChecked_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 4, 3, 1, 3),
    _CcacEventTypeChecked_Type()
)
ccacEventTypeChecked.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacEventTypeChecked.setStatus("current")
if mibBuilder.loadTexts:
    ccacEventTypeChecked.setDescription("The object specifies the monitored event type when the threshold was crossed.")
_CcacEventResourceUtilization_Type = Unsigned32
_CcacEventResourceUtilization_Object = MibTableColumn
ccacEventResourceUtilization = _CcacEventResourceUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 4, 3, 1, 4),
    _CcacEventResourceUtilization_Type()
)
ccacEventResourceUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacEventResourceUtilization.setStatus("current")
if mibBuilder.loadTexts:
    ccacEventResourceUtilization.setDescription("This object specifies the resource utilization when the threshold was crossed.")
_CcacEventThreshCrosses_Type = Unsigned32
_CcacEventThreshCrosses_Object = MibTableColumn
ccacEventThreshCrosses = _CcacEventThreshCrosses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 4, 3, 1, 5),
    _CcacEventThreshCrosses_Type()
)
ccacEventThreshCrosses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacEventThreshCrosses.setStatus("current")
if mibBuilder.loadTexts:
    ccacEventThreshCrosses.setDescription("This object specifies the number of times that the threshold was crossed.")
_CcacEventTimeStamp_Type = TimeStamp
_CcacEventTimeStamp_Object = MibTableColumn
ccacEventTimeStamp = _CcacEventTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 1, 4, 3, 1, 6),
    _CcacEventTimeStamp_Type()
)
ccacEventTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccacEventTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    ccacEventTimeStamp.setDescription("This object specifies the value of the sysUpTime object at the time the notification was generated.")
_CiscoCableAdmCtrlMIBConform_ObjectIdentity = ObjectIdentity
ciscoCableAdmCtrlMIBConform = _CiscoCableAdmCtrlMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 2)
)
_CiscoCableAdmCtrlCompliances_ObjectIdentity = ObjectIdentity
ciscoCableAdmCtrlCompliances = _CiscoCableAdmCtrlCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 2, 1)
)
_CiscoCableAdmCtrlMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCableAdmCtrlMIBGroups = _CiscoCableAdmCtrlMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 2, 2)
)

# Managed Objects groups

ciscoCableAdmCtrlConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 2, 2, 1)
)
ciscoCableAdmCtrlConfigGroup.setObjects(
      *(("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacNotifyEnable"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacEventMonitoring"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacSysRscConfigStatus"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacSysRscConfigMinorThreshold"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacSysRscConfigMajorThreshold"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacSysRscConfigCritThreshold"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsConfigStatus"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsConfigMinorThreshold"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsConfigMajorThreshold"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsConfigExclusivePercent"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsConfigNonExclusivePercent"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsConfigStatus"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsConfigMinorThreshold"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsConfigMajorThreshold"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsConfigExclusivePercent"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsConfigNonExclusivePercent"))
)
if mibBuilder.loadTexts:
    ciscoCableAdmCtrlConfigGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoCableAdmCtrlConfigGroup.setDescription("A collection of objects providing the event monitoring and notification configuration. This group is deprecated by ciscoCableAdmCtrlConfigGroupRev1.")

ciscoCableAdmCtrlStatGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 2, 2, 2)
)
ciscoCableAdmCtrlStatGroup.setObjects(
      *(("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacSysRscUtilization"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacSysRscMinorCrosses"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacSysRscMajorCrosses"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacSysRscCountersDscTime"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacSysRscCriticalCrosses"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsUtilization"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsMinorCrosses"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsMajorCrosses"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsExclusiveCrosses"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsCountersDscTime"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsUtilization"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsMinorCrosses"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsMajorCrosses"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsExclusiveCrosses"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsCountersDscTime"))
)
if mibBuilder.loadTexts:
    ciscoCableAdmCtrlStatGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoCableAdmCtrlStatGroup.setDescription("A collection of objects providing admission control data based on resources. This group is deprecated by ciscoCableAdmCtrlStatGroupRev1.")

ciscoCableAdmCtrlEventHistGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 2, 2, 3)
)
ciscoCableAdmCtrlEventHistGroup.setObjects(
      *(("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacEventHistTableSize"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacEventHistLastIndex"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacEventThreshObjectInstance"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacEventTypeChecked"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacEventResourceUtilization"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacEventThreshCrosses"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacEventTimeStamp"))
)
if mibBuilder.loadTexts:
    ciscoCableAdmCtrlEventHistGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCableAdmCtrlEventHistGroup.setDescription("A collection of objects defining event logging.")

ciscoCableAdmCtrlConfigGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 2, 2, 5)
)
ciscoCableAdmCtrlConfigGroupRev1.setObjects(
      *(("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacNotifyEnable"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacEventMonitoring"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacSysRscConfigStatus"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacSysRscConfigMinorThreshold"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacSysRscConfigMajorThreshold"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacSysRscConfigCritThreshold"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsConfigRevAppBucketName"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsConfigRevStatus"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsConfigRevMinorThreshold"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsConfigRevMajorThreshold"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsConfigRevExclusivePercent"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsConfigRevNonExclusivePercent"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsConfigRevStorageType"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsConfigRevStatus"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsConfigRevMinorThreshold"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsConfigRevMajorThreshold"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsConfigRevExclusivePercent"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsConfigRevNonExclusivePercent"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsConfigRevAppBucketName"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsConfigRevStorageType"))
)
if mibBuilder.loadTexts:
    ciscoCableAdmCtrlConfigGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCableAdmCtrlConfigGroupRev1.setDescription("A collection of objects providing the event monitoring and notification configuration. This group deprecates ciscoCableAdmCtrlConfigGroup.")

ciscoCableAdmCtrlStatGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 2, 2, 6)
)
ciscoCableAdmCtrlStatGroupRev1.setObjects(
      *(("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacSysRscUtilization"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacSysRscMinorCrosses"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacSysRscMajorCrosses"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacSysRscCountersDscTime"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacSysRscCriticalCrosses"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsRevUtilization"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsRevMinorCrosses"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsRevMajorCrosses"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsRevExclusiveCrosses"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacUsRevCountersDscTime"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsRevUtilization"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsRevMinorCrosses"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsRevMajorCrosses"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsRevExclusiveCrosses"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacDsRevCountersDscTime"))
)
if mibBuilder.loadTexts:
    ciscoCableAdmCtrlStatGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCableAdmCtrlStatGroupRev1.setDescription("A collection of objects providing admission control data based on resources. This group deprecates ciscoCableAdmCtrlStatGroup.")


# Notification objects

ccacNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 0, 1)
)
ccacNotification.setObjects(
      *(("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacEventThreshObjectInstance"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacEventTypeChecked"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacEventResourceUtilization"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacEventThreshCrosses"))
)
if mibBuilder.loadTexts:
    ccacNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccacNotification.setDescription("This notification is sent when the monitoring threshold value is crossed.")


# Notifications groups

ciscoCableAdmCtrlNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 2, 2, 4)
)
ciscoCableAdmCtrlNotifGroup.setObjects(
    ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ccacNotification")
)
if mibBuilder.loadTexts:
    ciscoCableAdmCtrlNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCableAdmCtrlNotifGroup.setDescription("Notification implemented in CMTS for managing and monitoring CMTS system resources, upstream channel bandwidth, downstream bandwidth.")


# Agent capabilities


# Module compliance

ciscoCableAdmCtrlCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 2, 1, 1)
)
ciscoCableAdmCtrlCompliance.setObjects(
      *(("CISCO-CABLE-ADMISSION-CTRL-MIB", "ciscoCableAdmCtrlConfigGroup"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ciscoCableAdmCtrlStatGroup"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ciscoCableAdmCtrlEventHistGroup"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ciscoCableAdmCtrlNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoCableAdmCtrlCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoCableAdmCtrlCompliance.setDescription("The compliance statement for entities which implement the Cisco Cable Admission Control MIB. This statement is deprecated by ciscoCableAdmCtrlComplianceRev.")

ciscoCableAdmCtrlComplianceRev = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 450, 2, 1, 2)
)
ciscoCableAdmCtrlComplianceRev.setObjects(
      *(("CISCO-CABLE-ADMISSION-CTRL-MIB", "ciscoCableAdmCtrlConfigGroupRev1"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ciscoCableAdmCtrlStatGroupRev1"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ciscoCableAdmCtrlEventHistGroup"),
        ("CISCO-CABLE-ADMISSION-CTRL-MIB", "ciscoCableAdmCtrlNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoCableAdmCtrlComplianceRev.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCableAdmCtrlComplianceRev.setDescription("The compliance statement for entities which implement the Cisco Cable Admission Control MIB. This compliance module deprecates ciscoCableAdmCtrlCompliance.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CABLE-ADMISSION-CTRL-MIB",
    **{"Percent": Percent,
       "NonZeroPercent": NonZeroPercent,
       "TenthPercent": TenthPercent,
       "CcacSchedulingType": CcacSchedulingType,
       "CcacApplicationBucketType": CcacApplicationBucketType,
       "QoSServiceClassNameOrNull": QoSServiceClassNameOrNull,
       "CcacMonitoredEvent": CcacMonitoredEvent,
       "CcacSysRscMonitoredType": CcacSysRscMonitoredType,
       "CcacDSTrafficMonitoredType": CcacDSTrafficMonitoredType,
       "ciscoCableAdmCtrlMIB": ciscoCableAdmCtrlMIB,
       "ciscoCableAdmCtrlMIBNotifs": ciscoCableAdmCtrlMIBNotifs,
       "ccacNotification": ccacNotification,
       "ciscoCableAdmCtrlMIBObjects": ciscoCableAdmCtrlMIBObjects,
       "ccacObjects": ccacObjects,
       "ccacNotifyEnable": ccacNotifyEnable,
       "ccacEventMonitoring": ccacEventMonitoring,
       "ccacConfigObjects": ccacConfigObjects,
       "ccacSysRscConfigTable": ccacSysRscConfigTable,
       "ccacSysRscConfigEntry": ccacSysRscConfigEntry,
       "ccacSysRscConfigResourceType": ccacSysRscConfigResourceType,
       "ccacSysRscConfigStatus": ccacSysRscConfigStatus,
       "ccacSysRscConfigMinorThreshold": ccacSysRscConfigMinorThreshold,
       "ccacSysRscConfigMajorThreshold": ccacSysRscConfigMajorThreshold,
       "ccacSysRscConfigCritThreshold": ccacSysRscConfigCritThreshold,
       "ccacUsConfigTable": ccacUsConfigTable,
       "ccacUsConfigEntry": ccacUsConfigEntry,
       "ccacUsConfigIfIndex": ccacUsConfigIfIndex,
       "ccacUsConfigSchedType": ccacUsConfigSchedType,
       "ccacUsConfigServiceClassName": ccacUsConfigServiceClassName,
       "ccacUsConfigStatus": ccacUsConfigStatus,
       "ccacUsConfigMinorThreshold": ccacUsConfigMinorThreshold,
       "ccacUsConfigMajorThreshold": ccacUsConfigMajorThreshold,
       "ccacUsConfigExclusivePercent": ccacUsConfigExclusivePercent,
       "ccacUsConfigNonExclusivePercent": ccacUsConfigNonExclusivePercent,
       "ccacDsConfigTable": ccacDsConfigTable,
       "ccacDsConfigEntry": ccacDsConfigEntry,
       "ccacDsConfigIfIndex": ccacDsConfigIfIndex,
       "ccacDsConfigTrafficType": ccacDsConfigTrafficType,
       "ccacDsConfigStatus": ccacDsConfigStatus,
       "ccacDsConfigMinorThreshold": ccacDsConfigMinorThreshold,
       "ccacDsConfigMajorThreshold": ccacDsConfigMajorThreshold,
       "ccacDsConfigExclusivePercent": ccacDsConfigExclusivePercent,
       "ccacDsConfigNonExclusivePercent": ccacDsConfigNonExclusivePercent,
       "ccacUsConfigRevTable": ccacUsConfigRevTable,
       "ccacUsConfigRevEntry": ccacUsConfigRevEntry,
       "ccacUsConfigRevIfIndex": ccacUsConfigRevIfIndex,
       "ccacUsConfigRevAppBucketIndex": ccacUsConfigRevAppBucketIndex,
       "ccacUsConfigRevAppBucketName": ccacUsConfigRevAppBucketName,
       "ccacUsConfigRevMinorThreshold": ccacUsConfigRevMinorThreshold,
       "ccacUsConfigRevMajorThreshold": ccacUsConfigRevMajorThreshold,
       "ccacUsConfigRevExclusivePercent": ccacUsConfigRevExclusivePercent,
       "ccacUsConfigRevNonExclusivePercent": ccacUsConfigRevNonExclusivePercent,
       "ccacUsConfigRevStorageType": ccacUsConfigRevStorageType,
       "ccacUsConfigRevStatus": ccacUsConfigRevStatus,
       "ccacDsConfigRevTable": ccacDsConfigRevTable,
       "ccacDsConfigRevEntry": ccacDsConfigRevEntry,
       "ccacDsConfigRevIfIndex": ccacDsConfigRevIfIndex,
       "ccacDsConfigRevAppBucketIndex": ccacDsConfigRevAppBucketIndex,
       "ccacDsConfigRevAppBucketName": ccacDsConfigRevAppBucketName,
       "ccacDsConfigRevMinorThreshold": ccacDsConfigRevMinorThreshold,
       "ccacDsConfigRevMajorThreshold": ccacDsConfigRevMajorThreshold,
       "ccacDsConfigRevExclusivePercent": ccacDsConfigRevExclusivePercent,
       "ccacDsConfigRevNonExclusivePercent": ccacDsConfigRevNonExclusivePercent,
       "ccacDsConfigRevStorageType": ccacDsConfigRevStorageType,
       "ccacDsConfigRevStatus": ccacDsConfigRevStatus,
       "ccacStatObjects": ccacStatObjects,
       "ccacSysRscTable": ccacSysRscTable,
       "ccacSysRscEntry": ccacSysRscEntry,
       "ccacSysRscType": ccacSysRscType,
       "ccacSysRscUtilization": ccacSysRscUtilization,
       "ccacSysRscMinorCrosses": ccacSysRscMinorCrosses,
       "ccacSysRscMajorCrosses": ccacSysRscMajorCrosses,
       "ccacSysRscCriticalCrosses": ccacSysRscCriticalCrosses,
       "ccacSysRscCountersDscTime": ccacSysRscCountersDscTime,
       "ccacUsTable": ccacUsTable,
       "ccacUsEntry": ccacUsEntry,
       "ccacUsSchedType": ccacUsSchedType,
       "ccacUsServiceClassName": ccacUsServiceClassName,
       "ccacUsUtilization": ccacUsUtilization,
       "ccacUsMinorCrosses": ccacUsMinorCrosses,
       "ccacUsMajorCrosses": ccacUsMajorCrosses,
       "ccacUsExclusiveCrosses": ccacUsExclusiveCrosses,
       "ccacUsCountersDscTime": ccacUsCountersDscTime,
       "ccacDsTable": ccacDsTable,
       "ccacDsEntry": ccacDsEntry,
       "ccacDsTrafficType": ccacDsTrafficType,
       "ccacDsUtilization": ccacDsUtilization,
       "ccacDsMinorCrosses": ccacDsMinorCrosses,
       "ccacDsMajorCrosses": ccacDsMajorCrosses,
       "ccacDsExclusiveCrosses": ccacDsExclusiveCrosses,
       "ccacDsCountersDscTime": ccacDsCountersDscTime,
       "ccacUsRevTable": ccacUsRevTable,
       "ccacUsRevEntry": ccacUsRevEntry,
       "ccacUsRevAppBucketIndex": ccacUsRevAppBucketIndex,
       "ccacUsRevUtilization": ccacUsRevUtilization,
       "ccacUsRevMinorCrosses": ccacUsRevMinorCrosses,
       "ccacUsRevMajorCrosses": ccacUsRevMajorCrosses,
       "ccacUsRevExclusiveCrosses": ccacUsRevExclusiveCrosses,
       "ccacUsRevCountersDscTime": ccacUsRevCountersDscTime,
       "ccacDsRevTable": ccacDsRevTable,
       "ccacDsRevEntry": ccacDsRevEntry,
       "ccacDsRevAppBucketIndex": ccacDsRevAppBucketIndex,
       "ccacDsRevUtilization": ccacDsRevUtilization,
       "ccacDsRevMinorCrosses": ccacDsRevMinorCrosses,
       "ccacDsRevMajorCrosses": ccacDsRevMajorCrosses,
       "ccacDsRevExclusiveCrosses": ccacDsRevExclusiveCrosses,
       "ccacDsRevCountersDscTime": ccacDsRevCountersDscTime,
       "ccacEventHistory": ccacEventHistory,
       "ccacEventHistTableSize": ccacEventHistTableSize,
       "ccacEventHistLastIndex": ccacEventHistLastIndex,
       "ccacEventHistoryTable": ccacEventHistoryTable,
       "ccacEventHistoryEntry": ccacEventHistoryEntry,
       "ccacEventHistoryIndex": ccacEventHistoryIndex,
       "ccacEventThreshObjectInstance": ccacEventThreshObjectInstance,
       "ccacEventTypeChecked": ccacEventTypeChecked,
       "ccacEventResourceUtilization": ccacEventResourceUtilization,
       "ccacEventThreshCrosses": ccacEventThreshCrosses,
       "ccacEventTimeStamp": ccacEventTimeStamp,
       "ciscoCableAdmCtrlMIBConform": ciscoCableAdmCtrlMIBConform,
       "ciscoCableAdmCtrlCompliances": ciscoCableAdmCtrlCompliances,
       "ciscoCableAdmCtrlCompliance": ciscoCableAdmCtrlCompliance,
       "ciscoCableAdmCtrlComplianceRev": ciscoCableAdmCtrlComplianceRev,
       "ciscoCableAdmCtrlMIBGroups": ciscoCableAdmCtrlMIBGroups,
       "ciscoCableAdmCtrlConfigGroup": ciscoCableAdmCtrlConfigGroup,
       "ciscoCableAdmCtrlStatGroup": ciscoCableAdmCtrlStatGroup,
       "ciscoCableAdmCtrlEventHistGroup": ciscoCableAdmCtrlEventHistGroup,
       "ciscoCableAdmCtrlNotifGroup": ciscoCableAdmCtrlNotifGroup,
       "ciscoCableAdmCtrlConfigGroupRev1": ciscoCableAdmCtrlConfigGroupRev1,
       "ciscoCableAdmCtrlStatGroupRev1": ciscoCableAdmCtrlStatGroupRev1}
)
