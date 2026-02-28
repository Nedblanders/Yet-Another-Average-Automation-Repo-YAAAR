# SNMP MIB module (CISCO-IF-THRESHOLD-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IF-THRESHOLD-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:35:04 2026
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

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoIfThresholdMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 218)
)
if mibBuilder.loadTexts:
    ciscoIfThresholdMIB.setRevisions(
        ("2001-09-14 00:00",
         "2001-06-14 00:00")
    )
if mibBuilder.loadTexts:
    ciscoIfThresholdMIB.setLastUpdated("200109140000Z")
if mibBuilder.loadTexts:
    ciscoIfThresholdMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIfThresholdMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-dwdm@cisco.com")
if mibBuilder.loadTexts:
    ciscoIfThresholdMIB.setDescription("This MIB module defines the managed objects that support monitoring of thresholds on interfaces. Configuration and monitoring of the thresholds is done through threshold templates that can be assigned to any subset of interfaces on the network element. More than one threshold template can be assigned to a given interface. This MIB module should be used when it is desired to apply a common set of thresholds to a subset of the available interfaces. If a threshold is to be applied to only one interface, then the EVENT-MIB or the RMON-MIB may be used as simpler alternatives. If a threshold is to be applied to all available interfaces, then the EVENT-MIB may be used as a simpler alternative.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CifthTemplateIndex(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )

    if mibBuilder.loadTexts:
        description = "An arbitrary integer that uniquely identifies a threshold template. The value for each threshold template must remain constant at least from one re-initialization of the agent's network management system to the next re-initialization. The value may change when the agent's network management system is rebooted or re-initialized."


class CifthTemplateIndexOrZero(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000),
    )

    if mibBuilder.loadTexts:
        description = "A value of either '0' or a valid template index. The distinguished value '0' indicates no template or no unassigned template index values are available."


class CifthThresholdIndex(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 63),
    )

    if mibBuilder.loadTexts:
        description = "An arbitrary integer that uniquely identifies a threshold within a threshold template. The value for each threshold must remain constant when the agent's network management system is rebooted or re-initialized."


class CifthThresholdList(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 8),
    )

    if mibBuilder.loadTexts:
        description = "A list of thresholds defined in a given template, in which each bit represents one threshold. The bits in the first octet represent thresholds identified by cifthThresholdIndex values 0 through 7, inclusive. The bits in the second octet represent thresholds identified by integer values 8 through 15, inclusive, and so forth. The least significant bit of an octet represents the threshold identified by the lowest integer value, and the most significant bit represents the threshold identified by the highest integer value. The figure shown below illustrates the format of a threshold list. Octet 1 Octet 8 7 6 5 4 3 2 1 0 7 6 5 4 3 2 1 0 +-+-+-+-+-+-+-+-+ +-+-+-+-+-+-+-+-+ | |...| | +-+-+-+-+-+-+-+-+ +-+-+-+-+-+-+-+-+ | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | | +- Threshold 56 | | | | | | | | | | | | | | +--- Threshold 57 | | | | | | | | | | | | | +----- Threshold 58 | | | | | | | | | | | | +------- Threshold 59 | | | | | | | | | | | +--------- Threshold 60 | | | | | | | | | | +----------- Threshold 61 | | | | | | | | | +------------- Threshold 62 | | | | | | | | +--------------- Threshold 63 | | | | | | | | : | | | | | | | | : | | | | | | | +--------------------- Threshold 0 | | | | | | +----------------------- Threshold 1 | | | | | +------------------------- Threshold 2 | | | | +--------------------------- Threshold 3 | | | +----------------------------- Threshold 4 | | +------------------------------- Threshold 5 | +--------------------------------- Threshold 6 +----------------------------------- Threshold 7 A bit value of '1' indicates that the threshold is being exceeded in current operation (i.e., the threshold is fired). A bit value of '0' indicates that the threshold is not being exceeded in current operation (i.e., the threshold is cleared). A threshold list of length N, where N < 8, represents a threshold list for which thresholds N*8 through 63 have the value of '0'. A special case is a threshold list having a length of '0', which represents a threshold list of all zeros."


class CifthThresholdSeverity(TextualConvention, Integer32):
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
        *(("fail", 1),
          ("degrade", 2),
          ("info", 3),
          ("other", 4))
    )

    if mibBuilder.loadTexts:
        description = "The severity of the condition when the threshold is fired. A smaller enumerated integer value indicates that the threshold exceeded condition is more severe. The value 'fail' indicates a hard failure condition where no data can be received, or where the data received has a large number of errors which makes it impossible to recover most of the data. The value 'degrade' indicates a soft failure condition in which data received on this interface is affected, but a significant portion of the data can be recovered. The value 'info' is used to raise attention to a condition that could possibly be an impending problem or to notify the customer of an event that improves operation."


class CifthThresholdSeverityOrZero(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4),
    )

    if mibBuilder.loadTexts:
        description = "A value of either '0' or a valid threshold severity."


# MIB Managed Objects in the order of their OIDs

_CIfThresholdMIBObjects_ObjectIdentity = ObjectIdentity
cIfThresholdMIBObjects = _CIfThresholdMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1)
)
_CifthTemplateGroup_ObjectIdentity = ObjectIdentity
cifthTemplateGroup = _CifthTemplateGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1)
)
_CifthTemplateIndexNext_Type = CifthTemplateIndexOrZero
_CifthTemplateIndexNext_Object = MibScalar
cifthTemplateIndexNext = _CifthTemplateIndexNext_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 1),
    _CifthTemplateIndexNext_Type()
)
cifthTemplateIndexNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cifthTemplateIndexNext.setStatus("current")
if mibBuilder.loadTexts:
    cifthTemplateIndexNext.setDescription("This object contains an appropriate value to be used for cifthTemplateIndex when creating entries in the cifthTemplateTable. The distinguished value 0 indicates that no unassigned entries are available. To obtain a suggested cifthTemplateIndex value for a new entry, the manager issues a management protocol retrieval operation to obtain the current value of this object. The manager may ignore this object and use alternative mechanisms for choosing an unused value of cifthTemplateIndex for a new entry. The agent will modify the value to the next unassigned index, when a new entry is created in cifthTemplateTable with the current value of this object. After deletion of an entry in cifthTemplateTable the agent will determine through its local policy when its index value will be made available for reuse.")
_CifthTemplateLastChange_Type = TimeStamp
_CifthTemplateLastChange_Object = MibScalar
cifthTemplateLastChange = _CifthTemplateLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 2),
    _CifthTemplateLastChange_Type()
)
cifthTemplateLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cifthTemplateLastChange.setStatus("current")
if mibBuilder.loadTexts:
    cifthTemplateLastChange.setDescription("This object specifies the value of sysUpTime at the last time there was either a change to any object in any entry in cifthTemplateTable, or an entry was created or destroyed in cifthTemplateTable. If no change to cifthTemplateTable has occurred since the last re-initialization of the local network management subsystem, then this object contains a zero value.")
_CifthTemplateTable_Object = MibTable
cifthTemplateTable = _CifthTemplateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cifthTemplateTable.setStatus("current")
if mibBuilder.loadTexts:
    cifthTemplateTable.setDescription("This table is used to create threshold templates. Each template includes one or more thresholds (defined in the cifthThresholdTable), and can be assigned to multiple interfaces. An interface may be associated with more than one template. The assignment of templates to interfaces is done in the cifthTemplateIfAssignTable.")
_CifthTemplateEntry_Object = MibTableRow
cifthTemplateEntry = _CifthTemplateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 3, 1)
)
cifthTemplateEntry.setIndexNames(
    (0, "CISCO-IF-THRESHOLD-MIB", "cifthTemplateIndex"),
)
if mibBuilder.loadTexts:
    cifthTemplateEntry.setStatus("current")
if mibBuilder.loadTexts:
    cifthTemplateEntry.setDescription("An entry describing the general properties of a threshold template. The template is created using the cifthTemplateRowStatus object. Prior to creating an entry in the table, the manager should obtain a unique value of cifthTemplateIndex by reading the cifthTemplateIndexNext object. The values of cifthTemplateName and cifthTemplateNotifyHoldDownType must be provided before activating the entry. After creating an entry, thresholds can be defined for the template by creating entries with the same value of cifthTemplateIndex in the cifthThresholdTable. The template can then be assigned to one or more interfaces using the cifthTemplateIfAssignTable. Once an entry has been activated, the value of cifthTemplateName cannot be modified. In order to use a new value of cifthTemplateName, a new template must be defined. The values of cifthTemplateNotifyHoldDownType and cifthTemplateNotifyHoldDownTime may be modified when the entry is active. See the description clause of cifthTemplateNotifyHoldDownType for further caveats on modification of that object.")
_CifthTemplateIndex_Type = CifthTemplateIndex
_CifthTemplateIndex_Object = MibTableColumn
cifthTemplateIndex = _CifthTemplateIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 3, 1, 1),
    _CifthTemplateIndex_Type()
)
cifthTemplateIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cifthTemplateIndex.setStatus("current")
if mibBuilder.loadTexts:
    cifthTemplateIndex.setDescription("An arbitrary integer that uniquely identifies a threshold template. The value for each threshold template must remain constant at least from one re-initialization of the agent's network management system to the next re-initialization. The value may change when the agent's network management system is rebooted or re-initialized.")


class _CifthTemplateName_Type(SnmpAdminString):
    """Custom type cifthTemplateName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CifthTemplateName_Type.__name__ = "SnmpAdminString"
_CifthTemplateName_Object = MibTableColumn
cifthTemplateName = _CifthTemplateName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 3, 1, 2),
    _CifthTemplateName_Type()
)
cifthTemplateName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cifthTemplateName.setStatus("current")
if mibBuilder.loadTexts:
    cifthTemplateName.setDescription("This object specifies a unique name associated with the threshold template by the management client, and provides a non-volatile 'handle' for the template. The name must not include whitespace characters. After this value has been written to the startup configuration, the agent must retain the value until a management client deletes it. The level of retention must span reboots and re-initializations of the agent, including those that result in different assignments to the value of cifthTemplateIndex associated with this template. Once an entry has been activated, this value cannot be modified. In order to use a new value of cifthTemplateName, a new template must be defined.")


class _CifthTemplateNotifyHoldDownType_Type(Integer32):
    """Custom type cifthTemplateNotifyHoldDownType based on Integer32"""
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
          ("holdDownTimer", 2),
          ("fireAndClearThresholds", 3))
    )


_CifthTemplateNotifyHoldDownType_Type.__name__ = "Integer32"
_CifthTemplateNotifyHoldDownType_Object = MibTableColumn
cifthTemplateNotifyHoldDownType = _CifthTemplateNotifyHoldDownType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 3, 1, 3),
    _CifthTemplateNotifyHoldDownType_Type()
)
cifthTemplateNotifyHoldDownType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cifthTemplateNotifyHoldDownType.setStatus("current")
if mibBuilder.loadTexts:
    cifthTemplateNotifyHoldDownType.setDescription("This object specifies the method used to prevent an excess of notifications from being generated when operation fluctuates around a threshold level. The value 'holdDownTimer' indicates that notifications for a given threshold and interface are suppressed for a short amount of time after each notification. The time value is specified in cifthTemplateNotifyHoldDownTime, which is instantiated only when this object is set to 'holdDownTimer'. After a notification is received for a given threshold and interface, the next notification for that threshold and interface will be generated after at least cifthTemplateNotifyHoldDownTime amount of time has passed, only when the threshold is next fired or cleared. The value 'fireAndClearThresholds' indicates that hysteresis is used. The management client configures two values for each threshold: one for asserting that the threshold has been exceeded (see cifthThresholdFiredValue), and a second value for asserting that the threshold is no longer being exceeded (see cifthThresholdClearedValue, which is instantiated only when this object is set to 'fireAndClearThresholds'). When this entry in cifthTemplateTable is active, this object may only be modified if there are no active entries in cifthThresholdTable with the same value of cifthTemplateIndex.")


class _CifthTemplateNotifyHoldDownTime_Type(Unsigned32):
    """Custom type cifthTemplateNotifyHoldDownTime based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 3600),
    )


_CifthTemplateNotifyHoldDownTime_Type.__name__ = "Unsigned32"
_CifthTemplateNotifyHoldDownTime_Object = MibTableColumn
cifthTemplateNotifyHoldDownTime = _CifthTemplateNotifyHoldDownTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 3, 1, 4),
    _CifthTemplateNotifyHoldDownTime_Type()
)
cifthTemplateNotifyHoldDownTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cifthTemplateNotifyHoldDownTime.setStatus("current")
if mibBuilder.loadTexts:
    cifthTemplateNotifyHoldDownTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cifthTemplateNotifyHoldDownTime.setDescription("The minimum amount of time between successive cifthIfThresholdFired or cifthIfThresholdCleared notifications for a given interface and template. This object is instantiated only when cifthTemplateNotifyHoldDownType is set to 'holdDownTimer'.")
_CifthTemplateRowStatus_Type = RowStatus
_CifthTemplateRowStatus_Object = MibTableColumn
cifthTemplateRowStatus = _CifthTemplateRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 3, 1, 5),
    _CifthTemplateRowStatus_Type()
)
cifthTemplateRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cifthTemplateRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cifthTemplateRowStatus.setDescription("This object is used to create and delete threshold templates. The values of cifthTemplateName and cifthTemplateNotifyHoldDownType must be provided before activating the entry. An entry can only be deleted when there are no active entries in the cifthTemplateIfAssignTable with the same value of cifthTemplateIndex. When an entry is deleted, all associated entries in the cifthThresholdTable are also deleted. After the entry has been activated, this object cannot be set to any value other than 'destroy'. The row status never changes to 'notInService' after reaching the value 'active'.")
_CifthThresholdLastChange_Type = TimeStamp
_CifthThresholdLastChange_Object = MibScalar
cifthThresholdLastChange = _CifthThresholdLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 4),
    _CifthThresholdLastChange_Type()
)
cifthThresholdLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cifthThresholdLastChange.setStatus("current")
if mibBuilder.loadTexts:
    cifthThresholdLastChange.setDescription("This object specifies the value of sysUpTime at the last time there was either a change to any object in any entry in cifthThresholdTable, or an entry was created or destroyed in cifthThresholdTable. If no change to cifthThresholdTable has occurred since the last re-initialization of the local network management subsystem, then this object contains a zero value.")
_CifthThresholdTable_Object = MibTable
cifthThresholdTable = _CifthThresholdTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 5)
)
if mibBuilder.loadTexts:
    cifthThresholdTable.setStatus("current")
if mibBuilder.loadTexts:
    cifthThresholdTable.setDescription("This table specifies the interface thresholds used in each template.")
_CifthThresholdEntry_Object = MibTableRow
cifthThresholdEntry = _CifthThresholdEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 5, 1)
)
cifthThresholdEntry.setIndexNames(
    (0, "CISCO-IF-THRESHOLD-MIB", "cifthTemplateIndex"),
    (0, "CISCO-IF-THRESHOLD-MIB", "cifthThresholdIndex"),
)
if mibBuilder.loadTexts:
    cifthThresholdEntry.setStatus("current")
if mibBuilder.loadTexts:
    cifthThresholdEntry.setDescription("An entry specifying an interface threshold used in a threshold template. The entry is created using the cifthThresholdRowStatus object. The values of cifthThresholdObject, cifthThresholdSeverity, cifthThresholdType, and cifthThresholdFiredValue must be provided before activating the entry. If the value of cifthTemplateNotifyHoldDownType in the cifthTemplateEntry with the same value of cifthTemplateIndex is 'fireAndClearThresholds', then the value of cifthThresholdClearedValue must also be provided before activating the entry. If the value of cifthThresholdType is other than 'rateOfIncreaseExponentXIfSpeed', then the value of cifthThresholdSampleInterval must also be provided before activating the entry. The agent should not allow creation of two entries in the table with the same values of cifthTemplateIndex, cifthThresholdObject, cifthThresholdSeverity, and cifthThresholdDirection. Once an entry has been activated, the values of cifthThresholdObject, cifthThresholdSeverity, cifthThresholdType, and cifthThresholdDirection cannot be modified. In order to use new values of these objects, a new threshold must be defined. The values of cifthThresholdDescr, cifthThresholdFiredValue, cifthThresholdClearedValue, cifthThresholdSampleInterval, and cifthThresholdApsSwitchover may be modified when the entry is active.")
_CifthThresholdIndex_Type = CifthThresholdIndex
_CifthThresholdIndex_Object = MibTableColumn
cifthThresholdIndex = _CifthThresholdIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 5, 1, 1),
    _CifthThresholdIndex_Type()
)
cifthThresholdIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cifthThresholdIndex.setStatus("current")
if mibBuilder.loadTexts:
    cifthThresholdIndex.setDescription("An arbitrary integer that uniquely identifies a threshold in a threshold template. The value for each threshold must remain constant when the agent's network management system is rebooted or re-initialized.")


class _CifthThresholdDescr_Type(SnmpAdminString):
    """Custom type cifthThresholdDescr based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CifthThresholdDescr_Type.__name__ = "SnmpAdminString"
_CifthThresholdDescr_Object = MibTableColumn
cifthThresholdDescr = _CifthThresholdDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 5, 1, 2),
    _CifthThresholdDescr_Type()
)
cifthThresholdDescr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cifthThresholdDescr.setStatus("current")
if mibBuilder.loadTexts:
    cifthThresholdDescr.setDescription("A description of the threshold's function and use. The description must not include carriage returns.")
_CifthThresholdObject_Type = ObjectIdentifier
_CifthThresholdObject_Object = MibTableColumn
cifthThresholdObject = _CifthThresholdObject_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 5, 1, 3),
    _CifthThresholdObject_Type()
)
cifthThresholdObject.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cifthThresholdObject.setStatus("current")
if mibBuilder.loadTexts:
    cifthThresholdObject.setDescription("The object to be compared against the threshold values. The object must be defined in a table indexed only by ifIndex. All of the instance portion of the object identifier is truncated, since the instance(s) to be compared against the threshold are identified using the cifthTemplateIfAssignTable. If the object has syntax 'Integer32', 'Unsigned32', or 'Gauge32', then cifthThresholdType should be set to 'absoluteValue'. If the object has syntax 'Counter32' or 'Counter64', then cifthThresholdType should be set to 'deltaValue' or 'rateOfIncreaseExponentXIfSpeed'.")
_CifthThresholdSeverity_Type = CifthThresholdSeverity
_CifthThresholdSeverity_Object = MibTableColumn
cifthThresholdSeverity = _CifthThresholdSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 5, 1, 4),
    _CifthThresholdSeverity_Type()
)
cifthThresholdSeverity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cifthThresholdSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cifthThresholdSeverity.setDescription("This object specifies the severity associated with the condition when the threshold is exceeded.")


class _CifthThresholdType_Type(Integer32):
    """Custom type cifthThresholdType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("absoluteValue", 1),
          ("deltaValue", 2),
          ("rateOfIncreaseExponentXIfSpeed", 3))
    )


_CifthThresholdType_Type.__name__ = "Integer32"
_CifthThresholdType_Object = MibTableColumn
cifthThresholdType = _CifthThresholdType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 5, 1, 5),
    _CifthThresholdType_Type()
)
cifthThresholdType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cifthThresholdType.setStatus("current")
if mibBuilder.loadTexts:
    cifthThresholdType.setDescription("The manner in which to compare cifthThresholdObject to cifthThresholdFiredValue and cifthThresholdClearedValue. The value 'absoluteValue' indicates that the value of cifthThresholdObject is to be compared directly to cifthThresholdFiredValue or cifthThresholdClearedValue. The value 'deltaValue' indicates that the difference between two successive samples of cifthThresholdObject is to be compared to cifthThresholdFiredValue or cifthThresholdClearedValue. The polling interval between successive samples is defined in cifthThresholdSampleInterval. The value 'rateOfIncreaseExponentXIfSpeed' indicates that the rate of increase of cifthThresholdObject is to be compared to the negated value of cifthThresholdFiredValue used as the exponent of 10, times the value of ifSpeed (if the value of ifSpeed is less than the maximum value) or ifHighSpeed (otherwise). For example, a value of cifthThresholdFiredValue of 5 on a gigabit ethernet interface indicates a threshold of 10^-5 times the interface speed, which is equal to 10,000 per second. When the value of this object is 'rateOfIncreaseExponentXIfSpeed', the polling interval between successive samples is determined automatically by the agent. When the object identified by cifthThresholdObject is a counter, a threshold type of 'deltaValue' or 'rateOfIncreaseExponentXIfSpeed' should be used. When the object identified by cifthThresholdObject is not a counter, a threshold type of 'absoluteValue' should be used.")


class _CifthThresholdDirection_Type(Integer32):
    """Custom type cifthThresholdDirection based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("rising", 1),
          ("falling", 2))
    )


_CifthThresholdDirection_Type.__name__ = "Integer32"
_CifthThresholdDirection_Object = MibTableColumn
cifthThresholdDirection = _CifthThresholdDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 5, 1, 6),
    _CifthThresholdDirection_Type()
)
cifthThresholdDirection.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cifthThresholdDirection.setStatus("current")
if mibBuilder.loadTexts:
    cifthThresholdDirection.setDescription("This object indicates which direction of movement causes the threshold to fire. The value 'rising' indicates that the threshold is fired when the current sampled value is numerically greater than or equal to the value of cifthThresholdFiredValue, and the threshold was considered to be cleared at the last sampling interval. If the value of the corresponding cifthTemplateNotifyHoldDownType object is 'fireAndClearThresholds', the threshold is cleared when the current sampled value is less than the value of cifthThresholdClearedValue, and the threshold was considered to be fired at the last sampling interval. If the value of the corresponding cifthTemplateNotifyHoldDownType object is other than 'fireAndClearThresholds', the threshold is cleared when the current sampled value is less than the value of cifthThresholdFiredValue, and the threshold was considered to be fired at the last sampling interval. The value 'falling' indicates that the threshold is fired when the current sampled value is numerically less than or equal to the value of cifthThresholdFiredValue, and the threshold was considered to be cleared at the last sampling interval. If the value of the corresponding cifthTemplateNotifyHoldDownType object is 'fireAndClearThresholds', the threshold is cleared when the current sampled value is greater than the value of cifthThresholdClearedValue, and the threshold was considered to be fired at the last sampling interval. If the value of the corresponding cifthTemplateNotifyHoldDownType object is other than 'fireAndClearThresholds', the threshold is cleared when the current sampled value is greater than the value of cifthThresholdFiredValue, and the threshold was considered to be fired at the last sampling interval.")


class _CifthThresholdFiredValue_Type(Integer32):
    """Custom type cifthThresholdFiredValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-2147483648, 2147483647),
    )


_CifthThresholdFiredValue_Type.__name__ = "Integer32"
_CifthThresholdFiredValue_Object = MibTableColumn
cifthThresholdFiredValue = _CifthThresholdFiredValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 5, 1, 7),
    _CifthThresholdFiredValue_Type()
)
cifthThresholdFiredValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cifthThresholdFiredValue.setStatus("current")
if mibBuilder.loadTexts:
    cifthThresholdFiredValue.setDescription("A threshold value to check against the object identified in cifthThresholdObject. If the value of cifthThresholdDirection is 'rising', then the threshold is fired when the current sampled value (absolute, delta, or rate of increase, depending on the value of cifthThresholdType) of the object identified in cifthThresholdObject is greater than or equal to this value. If the value of cifthThresholdDirection is 'falling', then the threshold is fired when the current sampled value (absolute, delta, or rate of increase, depending on the value of cifthThresholdType) of the object identified in cifthThresholdObject is less than or equal to this value.")


class _CifthThresholdClearedValue_Type(Integer32):
    """Custom type cifthThresholdClearedValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-2147483648, 2147483647),
    )


_CifthThresholdClearedValue_Type.__name__ = "Integer32"
_CifthThresholdClearedValue_Object = MibTableColumn
cifthThresholdClearedValue = _CifthThresholdClearedValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 5, 1, 8),
    _CifthThresholdClearedValue_Type()
)
cifthThresholdClearedValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cifthThresholdClearedValue.setStatus("current")
if mibBuilder.loadTexts:
    cifthThresholdClearedValue.setDescription("A threshold value to check against the object identified in cifthThresholdObject. If the value of cifthThresholdDirection is 'rising', then the threshold is cleared when the current sampled value (absolute, delta, or rate of increase, depending on the value of cifthThresholdType) of the object identified in cifthThresholdObject is less than this value. If the value of cifthThresholdDirection is 'falling', then the threshold is cleared when the current sampled value (absolute, delta, or rate of increase, depending on the value of cifthThresholdType) of the object identified in cifthThresholdObject is greater than this value. This object is instantiated only when the value of cifthTemplateNotifyHoldDownType in the cifthTemplateEntry with the same value of cifthTemplateIndex is 'fireAndClearThresholds'.")


class _CifthThresholdSampleInterval_Type(Unsigned32):
    """Custom type cifthThresholdSampleInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(5, 900000),
    )


_CifthThresholdSampleInterval_Type.__name__ = "Unsigned32"
_CifthThresholdSampleInterval_Object = MibTableColumn
cifthThresholdSampleInterval = _CifthThresholdSampleInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 5, 1, 9),
    _CifthThresholdSampleInterval_Type()
)
cifthThresholdSampleInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cifthThresholdSampleInterval.setStatus("current")
if mibBuilder.loadTexts:
    cifthThresholdSampleInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cifthThresholdSampleInterval.setDescription("The number of milliseconds to wait between samples of the object identified in cifthThresholdObject. To encourage consistency in sampling, the interval is measured from the beginning of one check to the beginning of the next and the timer is restarted immediately when it expires, not when the check completes. This object is not instantiated when the value of cifthThresholdType is 'rateOfIncreaseExponentXIfSpeed'.")


class _CifthThresholdApsSwitchover_Type(TruthValue):
    """Custom type cifthThresholdApsSwitchover based on TruthValue"""
    defaultValue = 2


_CifthThresholdApsSwitchover_Type.__name__ = "TruthValue"
_CifthThresholdApsSwitchover_Object = MibTableColumn
cifthThresholdApsSwitchover = _CifthThresholdApsSwitchover_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 5, 1, 10),
    _CifthThresholdApsSwitchover_Type()
)
cifthThresholdApsSwitchover.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cifthThresholdApsSwitchover.setStatus("current")
if mibBuilder.loadTexts:
    cifthThresholdApsSwitchover.setDescription("This object indicates whether automatic protection switching (APS) switchover should be triggered, if applicable, when the threshold is fired. The value of this object takes effect when the template identified by cifthTemplateIndex is assigned to an interface that is part of an APS group. One way to configure an interface in an APS group is using the cApsChanConfigTable in the CISCO-APS-MIB.")
_CifthThresholdRowStatus_Type = RowStatus
_CifthThresholdRowStatus_Object = MibTableColumn
cifthThresholdRowStatus = _CifthThresholdRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 1, 5, 1, 11),
    _CifthThresholdRowStatus_Type()
)
cifthThresholdRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cifthThresholdRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cifthThresholdRowStatus.setDescription("This object is used to create and delete thresholds in templates. A new entry can only be created when there is an active entry in the cifthTemplateTable with the same value of cifthTemplateIndex. The values of cifthThresholdObject, cifthThresholdSeverity, cifthThresholdType, and cifthThresholdFiredValue must be provided before activating the entry. If the value of cifthTemplateNotifyHoldDownType in the cifthTemplateEntry with the same value of cifthTemplateIndex is 'fireAndClearThresholds', then the value of cifthThresholdClearedValue must also be provided before activating the entry. If the value of cifthThresholdType is other than 'rateOfIncreaseExponentXIfSpeed', then the value of cifthThresholdSampleInterval must also be provided before activating the entry. When an entry is activated, if there are any entries in cifthTemplateIfAssignTable with the same value of cifthTemplateIndex, then the threshold is activated on all interfaces identified in those entries that have instances of the object identified by cifthThresholdObject. When an entry is destroyed, if there are any entries in cifthTemplateIfAssignTable with the same value of cifthTemplateIndex, then the threshold is de-activated on the interfaces identified in those entries. If there are any entries in cifthIfThresholdFiredTable with cifthIfThresholdFiredTemplate value equal to this value of cifthTemplateIndex, then the bit in cifthIfThresholdsFired corresponding to this threshold is cleared in all such entries. After the entry has been activated, this object cannot be set to any value other than 'destroy'. The row status never changes to 'notInService' after reaching the value 'active'.")
_CifthTemplateIfAssignGroup_ObjectIdentity = ObjectIdentity
cifthTemplateIfAssignGroup = _CifthTemplateIfAssignGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 2)
)
_CifthTemplateIfLastChange_Type = TimeStamp
_CifthTemplateIfLastChange_Object = MibScalar
cifthTemplateIfLastChange = _CifthTemplateIfLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 2, 1),
    _CifthTemplateIfLastChange_Type()
)
cifthTemplateIfLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cifthTemplateIfLastChange.setStatus("current")
if mibBuilder.loadTexts:
    cifthTemplateIfLastChange.setDescription("This object specifies the value of sysUpTime at the last time there was either a change to any object in any entry in cifthTemplateIfAssignTable, or an entry was created or destroyed in cifthTemplateIfAssignTable. If no change to cifthTemplateIfAssignTable has occurred since the last re-initialization of the local network management subsystem, then this object contains a zero value.")
_CifthTemplateIfAssignTable_Object = MibTable
cifthTemplateIfAssignTable = _CifthTemplateIfAssignTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cifthTemplateIfAssignTable.setStatus("current")
if mibBuilder.loadTexts:
    cifthTemplateIfAssignTable.setDescription("This table specifies the assignment of threshold templates to specific interfaces. Each threshold template may be assigned to multiple interfaces. Each interface may have multiple threshold templates assigned to it.")
_CifthTemplateIfAssignEntry_Object = MibTableRow
cifthTemplateIfAssignEntry = _CifthTemplateIfAssignEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 2, 2, 1)
)
cifthTemplateIfAssignEntry.setIndexNames(
    (0, "CISCO-IF-THRESHOLD-MIB", "cifthTemplateIndex"),
    (0, "CISCO-IF-THRESHOLD-MIB", "cifthTemplateIfAssignInterface"),
)
if mibBuilder.loadTexts:
    cifthTemplateIfAssignEntry.setStatus("current")
if mibBuilder.loadTexts:
    cifthTemplateIfAssignEntry.setDescription("An entry describing the assignment of a particular threshold template to a particular interface. The entry is created using the cifthTemplateIfAssignRowStatus object.")
_CifthTemplateIfAssignInterface_Type = InterfaceIndex
_CifthTemplateIfAssignInterface_Object = MibTableColumn
cifthTemplateIfAssignInterface = _CifthTemplateIfAssignInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 2, 2, 1, 1),
    _CifthTemplateIfAssignInterface_Type()
)
cifthTemplateIfAssignInterface.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cifthTemplateIfAssignInterface.setStatus("current")
if mibBuilder.loadTexts:
    cifthTemplateIfAssignInterface.setDescription("This object identifies an interface to which the template is assigned.")


class _CifthTemplateIfAssignOperStatus_Type(Integer32):
    """Custom type cifthTemplateIfAssignOperStatus based on Integer32"""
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


_CifthTemplateIfAssignOperStatus_Type.__name__ = "Integer32"
_CifthTemplateIfAssignOperStatus_Object = MibTableColumn
cifthTemplateIfAssignOperStatus = _CifthTemplateIfAssignOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 2, 2, 1, 2),
    _CifthTemplateIfAssignOperStatus_Type()
)
cifthTemplateIfAssignOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cifthTemplateIfAssignOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cifthTemplateIfAssignOperStatus.setDescription("This object indicates whether the threshold template identified by cifthTemplateIndex is operational on the interface identified by cifthTemplateIfAssignInterface. When the value of this object is 'up', this indicates that the thresholds in this template (identified by cifthTemplateIndex) are activated on this interface, with the following exception: If a threshold is defined on an object that does not have an instance for this interface, then the threshold is not activated on this interface. If any of the thresholds are being exceeded, then a corresponding entry exists in the cifthIfThresholdFiredTable. When the value of this object is 'down', this indicates that all thresholds in the template are de-activated on this interface and there is no corresponding entry in the cifthIfThresholdFiredTable, regardless of whether any of the thresholds in the template are being exceeded on this interface. One reason for a template not to be operational on an interface to which it is assigned is when the interface has two (or more) templates assigned to it that contain thresholds on the same object with the same severity and direction, i.e., thresholds with the same values of cifthThresholdObject, cifthThresholdSeverity, and cifthThresholdDirection. This may occur when a template is assigned to the interface, or when a threshold is added to a template that is already active on the interface. When this occurs, the implementation may operate on both (or all) threshold values, or it may take down one (or more) of the templates on this interface, which is indicated by changing the value of this object from 'up' to 'down'.")
_CifthTemplateIfAssignRowStatus_Type = RowStatus
_CifthTemplateIfAssignRowStatus_Object = MibTableColumn
cifthTemplateIfAssignRowStatus = _CifthTemplateIfAssignRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 2, 2, 1, 3),
    _CifthTemplateIfAssignRowStatus_Type()
)
cifthTemplateIfAssignRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cifthTemplateIfAssignRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cifthTemplateIfAssignRowStatus.setDescription("This object is used to create and delete entries in the table, assigning templates to interfaces and removing templates from interfaces, respectively. A new entry can only be created when there is an active entry in the cifthTemplateTable with the same value of cifthTemplateIndex. When an entry is activated, the thresholds in this template (identified by cifthTemplateIndex) are activated on this interface, with the following exception: If a threshold is defined on an object that does not have an instance for this interface, then the threshold is not activated on this interface. When an entry is destroyed, all thresholds in the template are de-activated on this interface and the corresponding entry in the cifthIfThresholdFiredTable is deleted, if it exists. After the entry has been activated, this object cannot be set to any value other than 'destroy'. The row status never changes to 'notInService' after reaching the value 'active'.")
_CifthIfThresholdFiredGroup_ObjectIdentity = ObjectIdentity
cifthIfThresholdFiredGroup = _CifthIfThresholdFiredGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 3)
)
_CifthThresholdFiredNotifyEnable_Type = CifthThresholdSeverityOrZero
_CifthThresholdFiredNotifyEnable_Object = MibScalar
cifthThresholdFiredNotifyEnable = _CifthThresholdFiredNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 3, 1),
    _CifthThresholdFiredNotifyEnable_Type()
)
cifthThresholdFiredNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cifthThresholdFiredNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    cifthThresholdFiredNotifyEnable.setDescription("This object specifies the minimum severity threshold governing the generation of cifthIfThresholdFired and cifthIfThresholdCleared notifications. For example, if the value of this object is set to 'degrade', then the agent generates these notifications if and only if the severity of the threshold being exceeded is 'degrade' or 'fail'. When the value is other than '0', the generation of cifthTemplateIfStatusChange notifications is also enabled. The value of '0' disables the generation of all notifications. By default, the value of this object is set to '0'.")
_CifthThresholdFiredLastChange_Type = TimeStamp
_CifthThresholdFiredLastChange_Object = MibScalar
cifthThresholdFiredLastChange = _CifthThresholdFiredLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 3, 2),
    _CifthThresholdFiredLastChange_Type()
)
cifthThresholdFiredLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cifthThresholdFiredLastChange.setStatus("current")
if mibBuilder.loadTexts:
    cifthThresholdFiredLastChange.setDescription("This object specifies the value of sysUpTime at the last time there was either a change to any object in any entry in cifthIfThresholdFiredTable, or an entry was added or deleted in cifthIfThresholdFiredTable. If no change to cifthIfThresholdFiredTable has occurred since the last re-initialization of the local network management subsystem, then this object contains a zero value.")
_CifthIfThresholdFiredTable_Object = MibTable
cifthIfThresholdFiredTable = _CifthIfThresholdFiredTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 3, 3)
)
if mibBuilder.loadTexts:
    cifthIfThresholdFiredTable.setStatus("current")
if mibBuilder.loadTexts:
    cifthIfThresholdFiredTable.setDescription("This table indicates the interfaces that currently have threshold fired conditions.")
_CifthIfThresholdFiredEntry_Object = MibTableRow
cifthIfThresholdFiredEntry = _CifthIfThresholdFiredEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 3, 3, 1)
)
cifthIfThresholdFiredEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IF-THRESHOLD-MIB", "cifthIfThresholdFiredTemplate"),
)
if mibBuilder.loadTexts:
    cifthIfThresholdFiredEntry.setStatus("current")
if mibBuilder.loadTexts:
    cifthIfThresholdFiredEntry.setDescription("An entry indicating an interface that currently has one or more threshold fired conditions based on one template.")
_CifthIfThresholdFiredTemplate_Type = CifthTemplateIndex
_CifthIfThresholdFiredTemplate_Object = MibTableColumn
cifthIfThresholdFiredTemplate = _CifthIfThresholdFiredTemplate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 3, 3, 1, 1),
    _CifthIfThresholdFiredTemplate_Type()
)
cifthIfThresholdFiredTemplate.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cifthIfThresholdFiredTemplate.setStatus("current")
if mibBuilder.loadTexts:
    cifthIfThresholdFiredTemplate.setDescription("This object specifies a template for which one or more of the thresholds are fired on this interface.")
_CifthIfThresholdsFired_Type = CifthThresholdList
_CifthIfThresholdsFired_Object = MibTableColumn
cifthIfThresholdsFired = _CifthIfThresholdsFired_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 3, 3, 1, 2),
    _CifthIfThresholdsFired_Type()
)
cifthIfThresholdsFired.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cifthIfThresholdsFired.setStatus("current")
if mibBuilder.loadTexts:
    cifthIfThresholdsFired.setDescription("This object specifies those thresholds that are currently being exceeded on this interface. If a threshold is currently being exceeded (i.e., the threshold is fired) on the interface, then the corresponding bit in the threshold list is set to one. Otherwise, the bit will be set to zero, or the bit will not be present. Only the first N octets are present in the threshold list, such that the highest octet present has at least one bit set to '1'. All higher octets with value '0' are truncated.")
_CifthIfLastThresholdFired_Type = CifthThresholdIndex
_CifthIfLastThresholdFired_Object = MibTableColumn
cifthIfLastThresholdFired = _CifthIfLastThresholdFired_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 3, 3, 1, 3),
    _CifthIfLastThresholdFired_Type()
)
cifthIfLastThresholdFired.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cifthIfLastThresholdFired.setStatus("current")
if mibBuilder.loadTexts:
    cifthIfLastThresholdFired.setDescription("This object specifies the last threshold fired or cleared on the interface.")
_CifthIfThresholdFiredLstChange_Type = TimeStamp
_CifthIfThresholdFiredLstChange_Object = MibTableColumn
cifthIfThresholdFiredLstChange = _CifthIfThresholdFiredLstChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 3, 3, 1, 4),
    _CifthIfThresholdFiredLstChange_Type()
)
cifthIfThresholdFiredLstChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cifthIfThresholdFiredLstChange.setStatus("current")
if mibBuilder.loadTexts:
    cifthIfThresholdFiredLstChange.setDescription("This object specifies the value of sysUpTime at the last time a threshold was fired or cleared on the interface.")
_CifthIfThresholdFiredLstSeverity_Type = CifthThresholdSeverity
_CifthIfThresholdFiredLstSeverity_Object = MibTableColumn
cifthIfThresholdFiredLstSeverity = _CifthIfThresholdFiredLstSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 3, 3, 1, 5),
    _CifthIfThresholdFiredLstSeverity_Type()
)
cifthIfThresholdFiredLstSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cifthIfThresholdFiredLstSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cifthIfThresholdFiredLstSeverity.setDescription("This object specifies the severity of the threshold that was last fired or cleared on the interface.")
_CifthIfThresholdFiredMaxSeverity_Type = CifthThresholdSeverity
_CifthIfThresholdFiredMaxSeverity_Object = MibTableColumn
cifthIfThresholdFiredMaxSeverity = _CifthIfThresholdFiredMaxSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 1, 3, 3, 1, 6),
    _CifthIfThresholdFiredMaxSeverity_Type()
)
cifthIfThresholdFiredMaxSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cifthIfThresholdFiredMaxSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cifthIfThresholdFiredMaxSeverity.setDescription("This object specifies the highest severity among the thresholds that are currently being exceeded on this interface.")
_CIfThresholdMIBNotifications_ObjectIdentity = ObjectIdentity
cIfThresholdMIBNotifications = _CIfThresholdMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 2)
)
_CifthMIBNotificationsPrefix_ObjectIdentity = ObjectIdentity
cifthMIBNotificationsPrefix = _CifthMIBNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 2, 0)
)
_CIfThresholdMIBConformance_ObjectIdentity = ObjectIdentity
cIfThresholdMIBConformance = _CIfThresholdMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 3)
)
_CIfThresholdMIBCompliances_ObjectIdentity = ObjectIdentity
cIfThresholdMIBCompliances = _CIfThresholdMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 3, 1)
)
_CIfThresholdMIBGroups_ObjectIdentity = ObjectIdentity
cIfThresholdMIBGroups = _CIfThresholdMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 3, 2)
)

# Managed Objects groups

cIfThresholdTemplateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 3, 2, 1)
)
cIfThresholdTemplateGroup.setObjects(
      *(("CISCO-IF-THRESHOLD-MIB", "cifthTemplateIndexNext"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthTemplateLastChange"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthTemplateName"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthTemplateNotifyHoldDownType"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthTemplateRowStatus"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthThresholdLastChange"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthThresholdDescr"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthThresholdObject"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthThresholdSeverity"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthThresholdType"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthThresholdDirection"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthThresholdFiredValue"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthThresholdSampleInterval"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthThresholdRowStatus"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthTemplateIfLastChange"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthTemplateIfAssignOperStatus"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthTemplateIfAssignRowStatus"))
)
if mibBuilder.loadTexts:
    cIfThresholdTemplateGroup.setStatus("current")
if mibBuilder.loadTexts:
    cIfThresholdTemplateGroup.setDescription("A collection of mandatory managed objects for configuration of threshold templates.")

cIfThresholdFiredGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 3, 2, 2)
)
cIfThresholdFiredGroup.setObjects(
      *(("CISCO-IF-THRESHOLD-MIB", "cifthThresholdFiredNotifyEnable"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthThresholdFiredLastChange"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthIfThresholdsFired"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthIfLastThresholdFired"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthIfThresholdFiredLstChange"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthIfThresholdFiredLstSeverity"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthIfThresholdFiredMaxSeverity"))
)
if mibBuilder.loadTexts:
    cIfThresholdFiredGroup.setStatus("current")
if mibBuilder.loadTexts:
    cIfThresholdFiredGroup.setDescription("A collection of mandatory managed objects for monitoring interfaces where thresholds have been exceeded.")

cifthHoldDownTimerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 3, 2, 3)
)
cifthHoldDownTimerGroup.setObjects(
    ("CISCO-IF-THRESHOLD-MIB", "cifthTemplateNotifyHoldDownTime")
)
if mibBuilder.loadTexts:
    cifthHoldDownTimerGroup.setStatus("current")
if mibBuilder.loadTexts:
    cifthHoldDownTimerGroup.setDescription("A collection of managed objects for configuration of a timer-based mechanism for suppression of excess notifications in a short time interval.")

cifthHoldDownHysteresisGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 3, 2, 4)
)
cifthHoldDownHysteresisGroup.setObjects(
    ("CISCO-IF-THRESHOLD-MIB", "cifthThresholdClearedValue")
)
if mibBuilder.loadTexts:
    cifthHoldDownHysteresisGroup.setStatus("current")
if mibBuilder.loadTexts:
    cifthHoldDownHysteresisGroup.setDescription("A collection of managed objects for configuration of threshold values used to assert that the threshold is no longer being exceeded. These objects are part of the hysteresis mechanism used to prevent excess notifications in a short time interval.")

cifthApsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 3, 2, 5)
)
cifthApsGroup.setObjects(
    ("CISCO-IF-THRESHOLD-MIB", "cifthThresholdApsSwitchover")
)
if mibBuilder.loadTexts:
    cifthApsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cifthApsGroup.setDescription("A collection of managed objects for configuration of APS switchover triggers based on interface thresholds.")


# Notification objects

cifthIfThresholdFired = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 2, 0, 1)
)
cifthIfThresholdFired.setObjects(
      *(("CISCO-IF-THRESHOLD-MIB", "cifthIfLastThresholdFired"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthIfThresholdFiredLstChange"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthIfThresholdFiredLstSeverity"))
)
if mibBuilder.loadTexts:
    cifthIfThresholdFired.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cifthIfThresholdFired.setDescription("The agent generates this notification when a threshold defined in a template is asserted on an interface. If a threshold is asserted for a given interface and template, cifthTemplateNotifyHoldDownTime is set to 'holdDownTimer' for that template, and this notification has recently been sent for the same threshold on the same interface, then this notification may be suppressed.")

cifthIfThresholdCleared = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 2, 0, 2)
)
cifthIfThresholdCleared.setObjects(
      *(("CISCO-IF-THRESHOLD-MIB", "cifthIfLastThresholdFired"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthIfThresholdFiredLstChange"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthIfThresholdFiredLstSeverity"))
)
if mibBuilder.loadTexts:
    cifthIfThresholdCleared.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cifthIfThresholdCleared.setDescription("The agent generates this notification when a threshold, that has previously fired, is cleared on an interface. If a threshold is cleared for a given interface and template, cifthTemplateNotifyHoldDownTime is set to 'holdDownTimer' for that template, and this notification has recently been sent for the same threshold on the same interface, then this notification may be suppressed.")

cifthTemplateIfStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 2, 0, 3)
)
cifthTemplateIfStatusChange.setObjects(
    ("CISCO-IF-THRESHOLD-MIB", "cifthTemplateIfAssignOperStatus")
)
if mibBuilder.loadTexts:
    cifthTemplateIfStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cifthTemplateIfStatusChange.setDescription("The agent generates this notification when a template comes up or goes down on an interface to which it is assigned, i.e., when the value of cifthTemplateIfAssignOperStatus changes. If a template becomes operationally down on an interface upon activation of a new entry in the cifthTemplateIfAssignTable, the agent generates this notification. The agent need not generate this notification when a new entry in the cifthTemplateIfAssignTable is activated, if the template becomes operational on the interface. The agent need not generate this notification when an entry in the cifthTemplateIfAssignTable is destroyed.")


# Notifications groups

cIfThresholdNotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 3, 2, 6)
)
cIfThresholdNotifsGroup.setObjects(
      *(("CISCO-IF-THRESHOLD-MIB", "cifthIfThresholdFired"),
        ("CISCO-IF-THRESHOLD-MIB", "cifthIfThresholdCleared"))
)
if mibBuilder.loadTexts:
    cIfThresholdNotifsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cIfThresholdNotifsGroup.setDescription("A collection of notifications generated when an interface has a threshold fired or a threshold cleared condition.")

cifthTemplateIfNotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 3, 2, 7)
)
cifthTemplateIfNotifsGroup.setObjects(
    ("CISCO-IF-THRESHOLD-MIB", "cifthTemplateIfStatusChange")
)
if mibBuilder.loadTexts:
    cifthTemplateIfNotifsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cifthTemplateIfNotifsGroup.setDescription("A collection of notifications related to the assignment of templates to interfaces.")


# Agent capabilities


# Module compliance

cIfThresholdMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 218, 3, 1, 1)
)
cIfThresholdMIBCompliance.setObjects(
      *(("CISCO-IF-THRESHOLD-MIB", "cIfThresholdTemplateGroup"),
        ("CISCO-IF-THRESHOLD-MIB", "cIfThresholdFiredGroup"),
        ("CISCO-IF-THRESHOLD-MIB", "cIfThresholdNotifsGroup"))
)
if mibBuilder.loadTexts:
    cIfThresholdMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cIfThresholdMIBCompliance.setDescription("The compliance statement for entities that implement the Cisco Interface Threshold MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IF-THRESHOLD-MIB",
    **{"CifthTemplateIndex": CifthTemplateIndex,
       "CifthTemplateIndexOrZero": CifthTemplateIndexOrZero,
       "CifthThresholdIndex": CifthThresholdIndex,
       "CifthThresholdList": CifthThresholdList,
       "CifthThresholdSeverity": CifthThresholdSeverity,
       "CifthThresholdSeverityOrZero": CifthThresholdSeverityOrZero,
       "ciscoIfThresholdMIB": ciscoIfThresholdMIB,
       "cIfThresholdMIBObjects": cIfThresholdMIBObjects,
       "cifthTemplateGroup": cifthTemplateGroup,
       "cifthTemplateIndexNext": cifthTemplateIndexNext,
       "cifthTemplateLastChange": cifthTemplateLastChange,
       "cifthTemplateTable": cifthTemplateTable,
       "cifthTemplateEntry": cifthTemplateEntry,
       "cifthTemplateIndex": cifthTemplateIndex,
       "cifthTemplateName": cifthTemplateName,
       "cifthTemplateNotifyHoldDownType": cifthTemplateNotifyHoldDownType,
       "cifthTemplateNotifyHoldDownTime": cifthTemplateNotifyHoldDownTime,
       "cifthTemplateRowStatus": cifthTemplateRowStatus,
       "cifthThresholdLastChange": cifthThresholdLastChange,
       "cifthThresholdTable": cifthThresholdTable,
       "cifthThresholdEntry": cifthThresholdEntry,
       "cifthThresholdIndex": cifthThresholdIndex,
       "cifthThresholdDescr": cifthThresholdDescr,
       "cifthThresholdObject": cifthThresholdObject,
       "cifthThresholdSeverity": cifthThresholdSeverity,
       "cifthThresholdType": cifthThresholdType,
       "cifthThresholdDirection": cifthThresholdDirection,
       "cifthThresholdFiredValue": cifthThresholdFiredValue,
       "cifthThresholdClearedValue": cifthThresholdClearedValue,
       "cifthThresholdSampleInterval": cifthThresholdSampleInterval,
       "cifthThresholdApsSwitchover": cifthThresholdApsSwitchover,
       "cifthThresholdRowStatus": cifthThresholdRowStatus,
       "cifthTemplateIfAssignGroup": cifthTemplateIfAssignGroup,
       "cifthTemplateIfLastChange": cifthTemplateIfLastChange,
       "cifthTemplateIfAssignTable": cifthTemplateIfAssignTable,
       "cifthTemplateIfAssignEntry": cifthTemplateIfAssignEntry,
       "cifthTemplateIfAssignInterface": cifthTemplateIfAssignInterface,
       "cifthTemplateIfAssignOperStatus": cifthTemplateIfAssignOperStatus,
       "cifthTemplateIfAssignRowStatus": cifthTemplateIfAssignRowStatus,
       "cifthIfThresholdFiredGroup": cifthIfThresholdFiredGroup,
       "cifthThresholdFiredNotifyEnable": cifthThresholdFiredNotifyEnable,
       "cifthThresholdFiredLastChange": cifthThresholdFiredLastChange,
       "cifthIfThresholdFiredTable": cifthIfThresholdFiredTable,
       "cifthIfThresholdFiredEntry": cifthIfThresholdFiredEntry,
       "cifthIfThresholdFiredTemplate": cifthIfThresholdFiredTemplate,
       "cifthIfThresholdsFired": cifthIfThresholdsFired,
       "cifthIfLastThresholdFired": cifthIfLastThresholdFired,
       "cifthIfThresholdFiredLstChange": cifthIfThresholdFiredLstChange,
       "cifthIfThresholdFiredLstSeverity": cifthIfThresholdFiredLstSeverity,
       "cifthIfThresholdFiredMaxSeverity": cifthIfThresholdFiredMaxSeverity,
       "cIfThresholdMIBNotifications": cIfThresholdMIBNotifications,
       "cifthMIBNotificationsPrefix": cifthMIBNotificationsPrefix,
       "cifthIfThresholdFired": cifthIfThresholdFired,
       "cifthIfThresholdCleared": cifthIfThresholdCleared,
       "cifthTemplateIfStatusChange": cifthTemplateIfStatusChange,
       "cIfThresholdMIBConformance": cIfThresholdMIBConformance,
       "cIfThresholdMIBCompliances": cIfThresholdMIBCompliances,
       "cIfThresholdMIBCompliance": cIfThresholdMIBCompliance,
       "cIfThresholdMIBGroups": cIfThresholdMIBGroups,
       "cIfThresholdTemplateGroup": cIfThresholdTemplateGroup,
       "cIfThresholdFiredGroup": cIfThresholdFiredGroup,
       "cifthHoldDownTimerGroup": cifthHoldDownTimerGroup,
       "cifthHoldDownHysteresisGroup": cifthHoldDownHysteresisGroup,
       "cifthApsGroup": cifthApsGroup,
       "cIfThresholdNotifsGroup": cIfThresholdNotifsGroup,
       "cifthTemplateIfNotifsGroup": cifthTemplateIfNotifsGroup}
)
