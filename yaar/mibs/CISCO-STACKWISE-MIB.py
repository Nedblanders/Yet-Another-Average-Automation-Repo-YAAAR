# SNMP MIB module (CISCO-STACKWISE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-STACKWISE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:05:55 2026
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

(EntPhysicalIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "EntPhysicalIndexOrZero")

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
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
 MacAddress,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoStackWiseMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 500)
)
if mibBuilder.loadTexts:
    ciscoStackWiseMIB.setRevisions(
        ("2016-04-16 00:00",
         "2015-11-24 00:00",
         "2011-12-12 00:00",
         "2010-02-01 00:00",
         "2008-06-10 00:00",
         "2005-10-12 00:00")
    )
if mibBuilder.loadTexts:
    ciscoStackWiseMIB.setLastUpdated("201604160000Z")
if mibBuilder.loadTexts:
    ciscoStackWiseMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoStackWiseMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: cs-dsbu@cisco.com")
if mibBuilder.loadTexts:
    ciscoStackWiseMIB.setDescription("This MIB module contain a collection of managed objects that apply to network devices supporting the Cisco StackWise(TM) technology. The StackWise technology provides a method for collectively utilizing a stack of switches to create a single switching unit. The data stack is used for switching data packets and, in power stack, switches are connected by special stack power cables to share power. Moreover, stackwise is the concept for combining multiple systems to give an impression of a single system so that is why both power stack and data stack are supported by single MIB. Terminology: Stack - A collection of switches connected by the Cisco StackWise technology. Master - The switch that is managing the stack. Member - A switch in the stack that is NOT the stack master. Ring - Components that makes up the connections between the switches in order to create a stack. Stackport - A special physical connector used by the ring. It is possible for a switch have more than one stackport. SDM - Switch Database Management. Stack Power - A collection of switches connected by special stack power cables to share the power of inter-connected power supplies across all switches requiring power. Stack Power is managed by a single data stack. Jack-Jack - It is a device that provides the Power Shelf capabilities required for Stack Power on the high-end. POE - Power Over Ethernet FEP - Front End Power Supply SOC - Sustained Overload Condition GLS - Graceful Load Shedding ILS - Immediate Load Shedding SRLS - System Ring Load Shedding SSLS - System Star Load Shedding")


# Types definitions


# TEXTUAL-CONVENTIONS



class CswPowerStackMode(TextualConvention, Integer32):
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
        *(("powerSharing", 1),
          ("redundant", 2),
          ("powerSharingStrict", 3),
          ("redundantStrict", 4))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is used to describe the mode of the power stack. Since the power stack could only run in either power sharing or redundant mode so this TC will also have only following valid values, powerSharing(1) :When a power stack is running in power sharing mode then all the power supplies in the power stack contributes towards the global power budget of the stack. redundant(2) :If the user wants the power stack to run in redundant mode then we will take the capacity of the largest power supply in the power stack out of power stack global power budget pool. powerSharingStrict(3):This mode is same as power sharing mode but, in this mode, the available power will always be more than the used power. redundantStrict(4) :This mode is same as redundant mode but, in this mode, the available power will always be more than the used power."


class CswPowerStackType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ring", 1),
          ("star", 2))
    )

    if mibBuilder.loadTexts:
        description = "This textual conventions is used to describe the type of the power stack. Since the power stack could only be configured in a ring or star topology so this TC will have only following valid values, ring(1): The power stack has been formed by connecting the switches in ring topology. star(2): The power stack has been formed by connecting the switches in star topology."


class CswSwitchNumber(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "A unique value, greater than zero, for each switch in a group of stackable switches."


class CswSwitchNumberOrZero(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "A unique value, greater than or equal to zero, for each switch in a group of stackable switches. A value of zero means that the switch number can not be determined. The value of zero is not unique."


class CswSwitchPriority(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "A value, greater than or equal to zero, that defines the priority of a switch in a group of stackable switches. The higher the value, the higher the priority."


# MIB Managed Objects in the order of their OIDs

_CiscoStackWiseMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoStackWiseMIBNotifs = _CiscoStackWiseMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0)
)
_CswMIBNotifications_ObjectIdentity = ObjectIdentity
cswMIBNotifications = _CswMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0)
)
_CiscoStackWiseMIBObjects_ObjectIdentity = ObjectIdentity
ciscoStackWiseMIBObjects = _CiscoStackWiseMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1)
)
_CswGlobals_ObjectIdentity = ObjectIdentity
cswGlobals = _CswGlobals_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 1)
)
_CswMaxSwitchNum_Type = CswSwitchNumber
_CswMaxSwitchNum_Object = MibScalar
cswMaxSwitchNum = _CswMaxSwitchNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 1, 1),
    _CswMaxSwitchNum_Type()
)
cswMaxSwitchNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswMaxSwitchNum.setStatus("current")
if mibBuilder.loadTexts:
    cswMaxSwitchNum.setDescription("The maximum number of switches that can be configured on this stack. This is also the maximum value that can be set by the cswSwitchNumNextReload object.")
_CswMaxSwitchConfigPriority_Type = CswSwitchPriority
_CswMaxSwitchConfigPriority_Object = MibScalar
cswMaxSwitchConfigPriority = _CswMaxSwitchConfigPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 1, 2),
    _CswMaxSwitchConfigPriority_Type()
)
cswMaxSwitchConfigPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswMaxSwitchConfigPriority.setStatus("current")
if mibBuilder.loadTexts:
    cswMaxSwitchConfigPriority.setDescription("The maximum configurable priority for a switch in this stack. Highest value equals highest priority. This is the highest value that can be set by the cswSwitchSwPriority object.")
_CswRingRedundant_Type = TruthValue
_CswRingRedundant_Object = MibScalar
cswRingRedundant = _CswRingRedundant_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 1, 3),
    _CswRingRedundant_Type()
)
cswRingRedundant.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswRingRedundant.setStatus("current")
if mibBuilder.loadTexts:
    cswRingRedundant.setDescription("A value of 'true' is returned when the stackports are connected in such a way that it forms a redundant ring.")
_CswEnableStackNotifications_Type = TruthValue
_CswEnableStackNotifications_Object = MibScalar
cswEnableStackNotifications = _CswEnableStackNotifications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 1, 4),
    _CswEnableStackNotifications_Type()
)
cswEnableStackNotifications.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cswEnableStackNotifications.setStatus("deprecated")
if mibBuilder.loadTexts:
    cswEnableStackNotifications.setDescription("This object indicates whether the system generates the notifications defined in this MIB or not. A value of 'false' will prevent the notifications from being sent.")


class _CswEnableIndividualStackNotifications_Type(Bits):
    """Custom type cswEnableIndividualStackNotifications based on Bits"""
    namedValues = NamedValues(
        *(("stackPortChange", 0),
          ("stackNewMaster", 1),
          ("stackMismatch", 2),
          ("stackRingRedundant", 3),
          ("stackNewMember", 4),
          ("stackMemberRemoved", 5),
          ("stackPowerLinkStatusChanged", 6),
          ("stackPowerPortOperStatusChanged", 7),
          ("stackPowerVersionMismatch", 8),
          ("stackPowerInvalidTopology", 9),
          ("stackPowerBudgetWarning", 10),
          ("stackPowerInvalidInputCurrent", 11),
          ("stackPowerInvalidOutputCurrent", 12),
          ("stackPowerUnderBudget", 13),
          ("stackPowerUnbalancedPowerSupplies", 14),
          ("stackPowerInsufficientPower", 15),
          ("stackPowerPriorityConflict", 16),
          ("stackPowerUnderVoltage", 17),
          ("stackPowerGLS", 18),
          ("stackPowerILS", 19),
          ("stackPowerSRLS", 20),
          ("stackPowerSSLS", 21),
          ("stackMemberToBeReloadedForUpgrade", 22))
    )

_CswEnableIndividualStackNotifications_Type.__name__ = "Bits"
_CswEnableIndividualStackNotifications_Object = MibScalar
cswEnableIndividualStackNotifications = _CswEnableIndividualStackNotifications_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 1, 5),
    _CswEnableIndividualStackNotifications_Type()
)
cswEnableIndividualStackNotifications.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cswEnableIndividualStackNotifications.setStatus("current")
if mibBuilder.loadTexts:
    cswEnableIndividualStackNotifications.setDescription("This object is used to enable/disable individual notifications defined in this MIB module. Turning on a particular bit would enable the corresponding trap and, similarly, turning off a particular bit would disable the corresponding trap. The following notifications are controlled by this object: stackPortChange(0): enables/disables cswStackPortChange notification. stackNewMaster(1): enables/disables cswStackNewMember notification. stackMismatch(2): enables/disables cswStackMismatch notification. stackRingRedundant(3): enables/disables cswStackRingRedundant notification. stackNewMember(4): enables/disables cswStackNewMember notification. stackMemberRemoved(5): enables/disables cswStackMemberRemoved notification. stackPowerLinkStatusChanged(6): enables/disables cswStackPowerPortLinkStatusChanged notification. stackPowerPortOperStatusChanged(7): enables/disables cswStackPowerPortOperStatusChanged notification. stackPowerVersionMismatch(8): enables/disables cswStackPowerVersionMismatch notification. stackPowerInvalidTopology(9): enables/disables cswStackPowerInvalidTopology notification stackPowerBudgetWarning(10): enables/disables cswStackPowerBudgetWarning notification. stackPowerInvalidInputCurrent(11): enables/disables cswStackPowerInvalidInputCurrent notification. stackPowerInvalidOutputCurrent(12): enables/disables cswStackPowerInvalidOutputCurrent notification. stackPowerUnderBudget(13): enables/disables cswStackPowerUnderBudget notification. stackPowerUnbalancedPowerSupplies(14): enables/disables cswStackPowerUnbalancedPowerSupplies notification. stackPowerInsufficientPower(15): enables/disables cswStackPowerInsufficientPower notification. stackPowerPriorityConflict(16): enables/disables cswStackPowerPriorityConflict notification. stackPowerUnderVoltage(17): enables/disables cswStackPowerUnderVoltage notification. stackPowerGLS(18): enables/disables cswStackPowerGLS notification. stackPowerILS(19): enables/disabled cswStackPowerILS notification. stackPowerSRLS(20): enables/disables cswStackPowerSRLS notification. stackPowerSSLS(21): enables/disables cswStackPowerSSLS notification. stackMemberToBeReloadedForUpgrade(22): enables/disables cswStackMemberToBeReloadedForUpgrade notification.")
_CswStackDomainNum_Type = Unsigned32
_CswStackDomainNum_Object = MibScalar
cswStackDomainNum = _CswStackDomainNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 1, 6),
    _CswStackDomainNum_Type()
)
cswStackDomainNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswStackDomainNum.setStatus("current")
if mibBuilder.loadTexts:
    cswStackDomainNum.setDescription("This object indicates distributed domain of the switch.Only Switches with the same domain number can be in the same dist ributed domain.0 means no switch domain configured.")
_CswStackType_Type = Unsigned32
_CswStackType_Object = MibScalar
cswStackType = _CswStackType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 1, 7),
    _CswStackType_Type()
)
cswStackType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswStackType.setStatus("current")
if mibBuilder.loadTexts:
    cswStackType.setDescription("This object indicates type of switch stack. value of Switch virtual domain determines if switch is distributed or conventional stack. 0 means stack is conventional back side stack.")
_CswStackBandWidth_Type = Unsigned32
_CswStackBandWidth_Object = MibScalar
cswStackBandWidth = _CswStackBandWidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 1, 8),
    _CswStackBandWidth_Type()
)
cswStackBandWidth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswStackBandWidth.setStatus("current")
if mibBuilder.loadTexts:
    cswStackBandWidth.setDescription("This object indicates stack bandwidth.")
_CswStackInfo_ObjectIdentity = ObjectIdentity
cswStackInfo = _CswStackInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2)
)
_CswSwitchInfoTable_Object = MibTable
cswSwitchInfoTable = _CswSwitchInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cswSwitchInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cswSwitchInfoTable.setDescription("This table contains information specific to switches in a stack. Every switch with an entry in the entPhysicalTable (ENTITY-MIB) whose entPhysicalClass is 'chassis' will have an entry in this table.")
_CswSwitchInfoEntry_Object = MibTableRow
cswSwitchInfoEntry = _CswSwitchInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 1, 1)
)
cswSwitchInfoEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cswSwitchInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cswSwitchInfoEntry.setDescription("A conceptual row in the cswSwitchInfoTable describing a switch information.")
_CswSwitchNumCurrent_Type = CswSwitchNumber
_CswSwitchNumCurrent_Object = MibTableColumn
cswSwitchNumCurrent = _CswSwitchNumCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 1, 1, 1),
    _CswSwitchNumCurrent_Type()
)
cswSwitchNumCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswSwitchNumCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cswSwitchNumCurrent.setDescription("This object contains the current switch identification number. This number should match any logical labeling on the switch. For example, a switch whose interfaces are labeled 'interface #3' this value should be 3.")
_CswSwitchNumNextReload_Type = CswSwitchNumberOrZero
_CswSwitchNumNextReload_Object = MibTableColumn
cswSwitchNumNextReload = _CswSwitchNumNextReload_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 1, 1, 2),
    _CswSwitchNumNextReload_Type()
)
cswSwitchNumNextReload.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cswSwitchNumNextReload.setStatus("current")
if mibBuilder.loadTexts:
    cswSwitchNumNextReload.setDescription("This object contains the cswSwitchNumCurrent to be used at next reload. The maximum value for this object is defined by the cswMaxSwitchNum object. Note: This object will contain 0 and cannot be set if the cswSwitchState value is other than 'ready'.")


class _CswSwitchRole_Type(Integer32):
    """Custom type cswSwitchRole based on Integer32"""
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
        *(("master", 1),
          ("member", 2),
          ("notMember", 3),
          ("standby", 4))
    )


_CswSwitchRole_Type.__name__ = "Integer32"
_CswSwitchRole_Object = MibTableColumn
cswSwitchRole = _CswSwitchRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 1, 1, 3),
    _CswSwitchRole_Type()
)
cswSwitchRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswSwitchRole.setStatus("current")
if mibBuilder.loadTexts:
    cswSwitchRole.setDescription("This object describes the function of the switch: master - stack master. member - active member of the stack. notMember - none-active stack member, see cswSwitchState for status. standby - stack standby switch.")
_CswSwitchSwPriority_Type = CswSwitchPriority
_CswSwitchSwPriority_Object = MibTableColumn
cswSwitchSwPriority = _CswSwitchSwPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 1, 1, 4),
    _CswSwitchSwPriority_Type()
)
cswSwitchSwPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cswSwitchSwPriority.setStatus("current")
if mibBuilder.loadTexts:
    cswSwitchSwPriority.setDescription("A number containing the priority of a switch. The switch with the highest priority will become the master. The maximum value for this object is defined by the cswMaxSwitchConfigPriority object. If after a reload the value of cswMaxSwitchConfigPriority changes to a smaller value, and the value of cswSwitchSwPriority has been previously set to a value greater or equal to the new cswMaxSwitchConfigPriority, then the SNMP agent must set cswSwitchSwPriority to the new cswMaxSwitchConfigPriority. Note: This object will contain the value of 0 if the cswSwitchState value is other than 'ready'.")
_CswSwitchHwPriority_Type = CswSwitchPriority
_CswSwitchHwPriority_Object = MibTableColumn
cswSwitchHwPriority = _CswSwitchHwPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 1, 1, 5),
    _CswSwitchHwPriority_Type()
)
cswSwitchHwPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswSwitchHwPriority.setStatus("current")
if mibBuilder.loadTexts:
    cswSwitchHwPriority.setDescription("This object contains the hardware priority of a switch. If two or more entries in this table have the same cswSwitchSwPriority value during the master election time, the switch with the highest cswSwitchHwPriority will become the master. Note: This object will contain the value of 0 if the cswSwitchState value is other than 'ready'.")


class _CswSwitchState_Type(Integer32):
    """Custom type cswSwitchState based on Integer32"""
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
              9,
              10,
              11)
        )
    )
    namedValues = NamedValues(
        *(("waiting", 1),
          ("progressing", 2),
          ("added", 3),
          ("ready", 4),
          ("sdmMismatch", 5),
          ("verMismatch", 6),
          ("featureMismatch", 7),
          ("newMasterInit", 8),
          ("provisioned", 9),
          ("invalid", 10),
          ("removed", 11))
    )


_CswSwitchState_Type.__name__ = "Integer32"
_CswSwitchState_Object = MibTableColumn
cswSwitchState = _CswSwitchState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 1, 1, 6),
    _CswSwitchState_Type()
)
cswSwitchState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswSwitchState.setStatus("current")
if mibBuilder.loadTexts:
    cswSwitchState.setDescription("The current state of a switch: waiting - Waiting for a limited time on other switches in the stack to come online. progressing - Master election or mismatch checks in progress. added - The switch is added to the stack. ready - The switch is operational. sdmMismatch - The SDM template configured on the master is not supported by the new member. verMismatch - The operating system version running on the master is different from the operating system version running on this member. featureMismatch - Some of the features configured on the master are not supported on this member. newMasterInit - Waiting for the new master to finish initialization after master switchover (Master Re-Init). provisioned - The switch is not an active member of the stack. invalid - The switch's state machine is in an invalid state. removed - The switch is removed from the stack.")
_CswSwitchMacAddress_Type = MacAddress
_CswSwitchMacAddress_Object = MibTableColumn
cswSwitchMacAddress = _CswSwitchMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 1, 1, 7),
    _CswSwitchMacAddress_Type()
)
cswSwitchMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswSwitchMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    cswSwitchMacAddress.setDescription("The MAC address of the switch. Note: This object will contain the value of 0000:0000:0000 if the cswSwitchState value is other than 'ready'.")
_CswSwitchSoftwareImage_Type = SnmpAdminString
_CswSwitchSoftwareImage_Object = MibTableColumn
cswSwitchSoftwareImage = _CswSwitchSoftwareImage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 1, 1, 8),
    _CswSwitchSoftwareImage_Type()
)
cswSwitchSoftwareImage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswSwitchSoftwareImage.setStatus("current")
if mibBuilder.loadTexts:
    cswSwitchSoftwareImage.setDescription("The software image type running on the switch. Note: This object will contain an empty string if the cswSwitchState value is other than 'ready'.")
_CswSwitchPowerBudget_Type = Unsigned32
_CswSwitchPowerBudget_Object = MibTableColumn
cswSwitchPowerBudget = _CswSwitchPowerBudget_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 1, 1, 9),
    _CswSwitchPowerBudget_Type()
)
cswSwitchPowerBudget.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswSwitchPowerBudget.setStatus("current")
if mibBuilder.loadTexts:
    cswSwitchPowerBudget.setUnits("Watts")
if mibBuilder.loadTexts:
    cswSwitchPowerBudget.setDescription("This object indicates the power budget of the switch.")
_CswSwitchPowerCommited_Type = Unsigned32
_CswSwitchPowerCommited_Object = MibTableColumn
cswSwitchPowerCommited = _CswSwitchPowerCommited_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 1, 1, 10),
    _CswSwitchPowerCommited_Type()
)
cswSwitchPowerCommited.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswSwitchPowerCommited.setStatus("current")
if mibBuilder.loadTexts:
    cswSwitchPowerCommited.setUnits("Watts")
if mibBuilder.loadTexts:
    cswSwitchPowerCommited.setDescription("This object indicates the power committed to the POE devices connected to the switch.")
_CswSwitchSystemPowerPriority_Type = Unsigned32
_CswSwitchSystemPowerPriority_Object = MibTableColumn
cswSwitchSystemPowerPriority = _CswSwitchSystemPowerPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 1, 1, 11),
    _CswSwitchSystemPowerPriority_Type()
)
cswSwitchSystemPowerPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cswSwitchSystemPowerPriority.setStatus("current")
if mibBuilder.loadTexts:
    cswSwitchSystemPowerPriority.setDescription("This specifies the system's power priority. In case of a power failure then the system with the highest system priority will be brought down last.")
_CswSwitchPoeDevicesLowPriority_Type = Unsigned32
_CswSwitchPoeDevicesLowPriority_Object = MibTableColumn
cswSwitchPoeDevicesLowPriority = _CswSwitchPoeDevicesLowPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 1, 1, 12),
    _CswSwitchPoeDevicesLowPriority_Type()
)
cswSwitchPoeDevicesLowPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cswSwitchPoeDevicesLowPriority.setStatus("current")
if mibBuilder.loadTexts:
    cswSwitchPoeDevicesLowPriority.setDescription("This object specifies the priority of the system's low priority POE devices.")
_CswSwitchPoeDevicesHighPriority_Type = Unsigned32
_CswSwitchPoeDevicesHighPriority_Object = MibTableColumn
cswSwitchPoeDevicesHighPriority = _CswSwitchPoeDevicesHighPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 1, 1, 13),
    _CswSwitchPoeDevicesHighPriority_Type()
)
cswSwitchPoeDevicesHighPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cswSwitchPoeDevicesHighPriority.setStatus("current")
if mibBuilder.loadTexts:
    cswSwitchPoeDevicesHighPriority.setDescription("This object specifies the priority of the system's high priority POE devices. In order to avoid losing the high priority POE devices before the low priority POE devices, this object's value must be greater than value of cswSwitchPoeDevicesLowPriority.")
_CswSwitchPowerAllocated_Type = Unsigned32
_CswSwitchPowerAllocated_Object = MibTableColumn
cswSwitchPowerAllocated = _CswSwitchPowerAllocated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 1, 1, 14),
    _CswSwitchPowerAllocated_Type()
)
cswSwitchPowerAllocated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswSwitchPowerAllocated.setStatus("current")
if mibBuilder.loadTexts:
    cswSwitchPowerAllocated.setUnits("Watts")
if mibBuilder.loadTexts:
    cswSwitchPowerAllocated.setDescription("This object indicates the power committed to the POE devices connected to the switch.")
_CswStackPortInfoTable_Object = MibTable
cswStackPortInfoTable = _CswStackPortInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cswStackPortInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPortInfoTable.setDescription("This table contains stackport specific information. There exists an entry in this table for every physical stack port that have an entry in the ifTable (IF-MIB).")
_CswStackPortInfoEntry_Object = MibTableRow
cswStackPortInfoEntry = _CswStackPortInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 2, 1)
)
cswStackPortInfoEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cswStackPortInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPortInfoEntry.setDescription("A conceptual row in the cswStackPortInfoTable. An entry contains information about a stackport.")


class _CswStackPortOperStatus_Type(Integer32):
    """Custom type cswStackPortOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("up", 1),
          ("down", 2),
          ("forcedDown", 3))
    )


_CswStackPortOperStatus_Type.__name__ = "Integer32"
_CswStackPortOperStatus_Object = MibTableColumn
cswStackPortOperStatus = _CswStackPortOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 2, 1, 1),
    _CswStackPortOperStatus_Type()
)
cswStackPortOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswStackPortOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPortOperStatus.setDescription("The state of the stackport. up - Connected and operational. down - Not connected to a neighboring switch or administrative down. forcedDown - Shut down by stack manager due to mismatch or stackport errors.")
_CswStackPortNeighbor_Type = EntPhysicalIndexOrZero
_CswStackPortNeighbor_Object = MibTableColumn
cswStackPortNeighbor = _CswStackPortNeighbor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 2, 1, 2),
    _CswStackPortNeighbor_Type()
)
cswStackPortNeighbor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswStackPortNeighbor.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPortNeighbor.setDescription("This object contains the value of the entPhysicalIndex of the switch's chassis to which this stackport is connected to. If the stackport is not connected, the value 0 is returned.")
_CswDistrStackLinkInfoTable_Object = MibTable
cswDistrStackLinkInfoTable = _CswDistrStackLinkInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cswDistrStackLinkInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cswDistrStackLinkInfoTable.setDescription("Distributed Stack Link Information.")
_CswDistrStackLinkInfoEntry_Object = MibTableRow
cswDistrStackLinkInfoEntry = _CswDistrStackLinkInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 3, 1)
)
cswDistrStackLinkInfoEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-STACKWISE-MIB", "cswDSLindex"),
)
if mibBuilder.loadTexts:
    cswDistrStackLinkInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cswDistrStackLinkInfoEntry.setDescription("An Entry containing information about DSL link.")


class _CswDSLindex_Type(Unsigned32):
    """Custom type cswDSLindex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2),
    )


_CswDSLindex_Type.__name__ = "Unsigned32"
_CswDSLindex_Object = MibTableColumn
cswDSLindex = _CswDSLindex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 3, 1, 1),
    _CswDSLindex_Type()
)
cswDSLindex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cswDSLindex.setStatus("current")
if mibBuilder.loadTexts:
    cswDSLindex.setDescription("This is index of the distributed stack link with respect to each interface port")


class _CswDistrStackLinkBundleOperStatus_Type(Integer32):
    """Custom type cswDistrStackLinkBundleOperStatus based on Integer32"""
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


_CswDistrStackLinkBundleOperStatus_Type.__name__ = "Integer32"
_CswDistrStackLinkBundleOperStatus_Object = MibTableColumn
cswDistrStackLinkBundleOperStatus = _CswDistrStackLinkBundleOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 3, 1, 2),
    _CswDistrStackLinkBundleOperStatus_Type()
)
cswDistrStackLinkBundleOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswDistrStackLinkBundleOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cswDistrStackLinkBundleOperStatus.setDescription("The state of the stackLink. up - Connected and operational. down - Not connected or administrative down.")
_CswDistrStackPhyPortInfoTable_Object = MibTable
cswDistrStackPhyPortInfoTable = _CswDistrStackPhyPortInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 4)
)
if mibBuilder.loadTexts:
    cswDistrStackPhyPortInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cswDistrStackPhyPortInfoTable.setDescription("This table contains objects for Distributed stack Link information Table.")
_CswDistrStackPhyPortInfoEntry_Object = MibTableRow
cswDistrStackPhyPortInfoEntry = _CswDistrStackPhyPortInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 4, 1)
)
cswDistrStackPhyPortInfoEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-STACKWISE-MIB", "cswDSLindex"),
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cswDistrStackPhyPortInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cswDistrStackPhyPortInfoEntry.setDescription("An Entry containing information about stack port that is part of Distributed Stack Link.")
_CswDistrStackPhyPort_Type = SnmpAdminString
_CswDistrStackPhyPort_Object = MibTableColumn
cswDistrStackPhyPort = _CswDistrStackPhyPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 4, 1, 1),
    _CswDistrStackPhyPort_Type()
)
cswDistrStackPhyPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswDistrStackPhyPort.setStatus("current")
if mibBuilder.loadTexts:
    cswDistrStackPhyPort.setDescription("This object indicates the name of distributed stack port.")


class _CswDistrStackPhyPortOperStatus_Type(Integer32):
    """Custom type cswDistrStackPhyPortOperStatus based on Integer32"""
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


_CswDistrStackPhyPortOperStatus_Type.__name__ = "Integer32"
_CswDistrStackPhyPortOperStatus_Object = MibTableColumn
cswDistrStackPhyPortOperStatus = _CswDistrStackPhyPortOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 4, 1, 2),
    _CswDistrStackPhyPortOperStatus_Type()
)
cswDistrStackPhyPortOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswDistrStackPhyPortOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cswDistrStackPhyPortOperStatus.setDescription("The state of the distributed stackport. up - Connected and operational. down - Not connected to a neighboring switch or administrative down.")
_CswDistrStackPhyPortNbr_Type = SnmpAdminString
_CswDistrStackPhyPortNbr_Object = MibTableColumn
cswDistrStackPhyPortNbr = _CswDistrStackPhyPortNbr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 4, 1, 3),
    _CswDistrStackPhyPortNbr_Type()
)
cswDistrStackPhyPortNbr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswDistrStackPhyPortNbr.setStatus("current")
if mibBuilder.loadTexts:
    cswDistrStackPhyPortNbr.setDescription("This object indicates the name of distributed stack port's neighbor.")
_CswDistrStackPhyPortNbrsw_Type = EntPhysicalIndexOrZero
_CswDistrStackPhyPortNbrsw_Object = MibTableColumn
cswDistrStackPhyPortNbrsw = _CswDistrStackPhyPortNbrsw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 2, 4, 1, 4),
    _CswDistrStackPhyPortNbrsw_Type()
)
cswDistrStackPhyPortNbrsw.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswDistrStackPhyPortNbrsw.setStatus("current")
if mibBuilder.loadTexts:
    cswDistrStackPhyPortNbrsw.setDescription("This object indicates the EntPhysicalIndex of the distributed stack port's neigbor switch.")
_CswStackPowerInfo_ObjectIdentity = ObjectIdentity
cswStackPowerInfo = _CswStackPowerInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 3)
)
_CswStackPowerInfoTable_Object = MibTable
cswStackPowerInfoTable = _CswStackPowerInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cswStackPowerInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerInfoTable.setDescription("This table holds the information about all the power stacks in a single data stack.")
_CswStackPowerInfoEntry_Object = MibTableRow
cswStackPowerInfoEntry = _CswStackPowerInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 3, 1, 1)
)
cswStackPowerInfoEntry.setIndexNames(
    (0, "CISCO-STACKWISE-MIB", "cswStackPowerStackNumber"),
)
if mibBuilder.loadTexts:
    cswStackPowerInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerInfoEntry.setDescription("An entry in the cswStackPowerInfoTable for each of the power stacks in a single data stack. This entry contains information regarding the power stack.")
_CswStackPowerStackNumber_Type = Unsigned32
_CswStackPowerStackNumber_Object = MibTableColumn
cswStackPowerStackNumber = _CswStackPowerStackNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 3, 1, 1, 1),
    _CswStackPowerStackNumber_Type()
)
cswStackPowerStackNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cswStackPowerStackNumber.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerStackNumber.setDescription("A unique value, greater than zero, to identify a power stack.")
_CswStackPowerMode_Type = CswPowerStackMode
_CswStackPowerMode_Object = MibTableColumn
cswStackPowerMode = _CswStackPowerMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 3, 1, 1, 2),
    _CswStackPowerMode_Type()
)
cswStackPowerMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cswStackPowerMode.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerMode.setDescription("This object specifies the information about the mode of the power stack. Power-sharing mode: All of the input power can be used for loads, and the total available power appears as one huge power supply. The power budget includes all power from all supplies. No power is set aside for power supply failures, so if a power supply fails, load shedding (shutting down of powered devices or switches) might occur. This is the default. Redundant mode: The largest power supply is removed from the power pool to be used as backup power in case one of the other power supplies fails. The available power budget is the total power minus the largest power supply. This reduces the available power in the pool for switches and powered devices to draw from, but in case of a failure or an extreme power load, there is less chance of having to shut down switches or powered devices. This is the recommended operating mode if your system has enough power. In addition, you can configure each mode to run a strict power budget or a non-strict (loose) power budget. If the mode is strict, the stack power needs cannot exceed the available power. When the power budgeted to devices reaches the maximum available PoE power, power is denied to the next device seeking power. In this mode the stack never goes into an over-budgeted power mode. When the mode is non-strict, budgeted power is allowed to exceed available power. This is normally not a problem because most devices do not run at full power and the chances of all powered devices in the stack requiring maximum power at the same time is small.")
_CswStackPowerMasterMacAddress_Type = MacAddress
_CswStackPowerMasterMacAddress_Object = MibTableColumn
cswStackPowerMasterMacAddress = _CswStackPowerMasterMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 3, 1, 1, 3),
    _CswStackPowerMasterMacAddress_Type()
)
cswStackPowerMasterMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswStackPowerMasterMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerMasterMacAddress.setDescription("This object indicates the Mac address of the power stack master.")
_CswStackPowerMasterSwitchNum_Type = Unsigned32
_CswStackPowerMasterSwitchNum_Object = MibTableColumn
cswStackPowerMasterSwitchNum = _CswStackPowerMasterSwitchNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 3, 1, 1, 4),
    _CswStackPowerMasterSwitchNum_Type()
)
cswStackPowerMasterSwitchNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswStackPowerMasterSwitchNum.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerMasterSwitchNum.setDescription("This object indicates the switch number of the power stack master. The value of this object would be zero if the power stack master is not part of this data stack.")
_CswStackPowerNumMembers_Type = Unsigned32
_CswStackPowerNumMembers_Object = MibTableColumn
cswStackPowerNumMembers = _CswStackPowerNumMembers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 3, 1, 1, 5),
    _CswStackPowerNumMembers_Type()
)
cswStackPowerNumMembers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswStackPowerNumMembers.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerNumMembers.setDescription("This object indicates the number of members in the power stack.")
_CswStackPowerType_Type = CswPowerStackType
_CswStackPowerType_Object = MibTableColumn
cswStackPowerType = _CswStackPowerType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 3, 1, 1, 6),
    _CswStackPowerType_Type()
)
cswStackPowerType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswStackPowerType.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerType.setDescription("This object indicates the topology of the power stack, that is, whether the switch is running in RING or STAR topology.")
_CswStackPowerName_Type = SnmpAdminString
_CswStackPowerName_Object = MibTableColumn
cswStackPowerName = _CswStackPowerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 3, 1, 1, 7),
    _CswStackPowerName_Type()
)
cswStackPowerName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cswStackPowerName.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerName.setDescription("This object specifies a unique name of this power stack. A zero-length string indicates no name is assigned.")
_CswStackPowerPortInfoTable_Object = MibTable
cswStackPowerPortInfoTable = _CswStackPowerPortInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cswStackPowerPortInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerPortInfoTable.setDescription("This table contains information about the stack power ports. There exists an entry in this table for each physical stack power port.")
_CswStackPowerPortInfoEntry_Object = MibTableRow
cswStackPowerPortInfoEntry = _CswStackPowerPortInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 3, 2, 1)
)
cswStackPowerPortInfoEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-STACKWISE-MIB", "cswStackPowerPortIndex"),
)
if mibBuilder.loadTexts:
    cswStackPowerPortInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerPortInfoEntry.setDescription("A conceptual row in the cswStackPowerPortInfoTable. This entry contains information about a power stack port.")
_CswStackPowerPortIndex_Type = Unsigned32
_CswStackPowerPortIndex_Object = MibTableColumn
cswStackPowerPortIndex = _CswStackPowerPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 3, 2, 1, 1),
    _CswStackPowerPortIndex_Type()
)
cswStackPowerPortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cswStackPowerPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerPortIndex.setDescription("A unique value, greater than zero, for each stack power port.")


class _CswStackPowerPortOperStatus_Type(Integer32):
    """Custom type cswStackPowerPortOperStatus based on Integer32"""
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


_CswStackPowerPortOperStatus_Type.__name__ = "Integer32"
_CswStackPowerPortOperStatus_Object = MibTableColumn
cswStackPowerPortOperStatus = _CswStackPowerPortOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 3, 2, 1, 2),
    _CswStackPowerPortOperStatus_Type()
)
cswStackPowerPortOperStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cswStackPowerPortOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerPortOperStatus.setDescription("This object is used to either set or unset the operational status of the stack port. This object will have following valid values, enabled(1) : The port is enabled disabled(2) : The port is forced down")
_CswStackPowerPortNeighborMacAddress_Type = MacAddress
_CswStackPowerPortNeighborMacAddress_Object = MibTableColumn
cswStackPowerPortNeighborMacAddress = _CswStackPowerPortNeighborMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 3, 2, 1, 3),
    _CswStackPowerPortNeighborMacAddress_Type()
)
cswStackPowerPortNeighborMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswStackPowerPortNeighborMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerPortNeighborMacAddress.setDescription("This objects indicates the port neighbor's Mac Address.")
_CswStackPowerPortNeighborSwitchNum_Type = CswSwitchNumberOrZero
_CswStackPowerPortNeighborSwitchNum_Object = MibTableColumn
cswStackPowerPortNeighborSwitchNum = _CswStackPowerPortNeighborSwitchNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 3, 2, 1, 4),
    _CswStackPowerPortNeighborSwitchNum_Type()
)
cswStackPowerPortNeighborSwitchNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswStackPowerPortNeighborSwitchNum.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerPortNeighborSwitchNum.setDescription("This objects indicates the port neighbor's switch number. If either there is no switch connected or the neighbor is not Jack-Jack then the value of this object is going to be 0.")


class _CswStackPowerPortLinkStatus_Type(Integer32):
    """Custom type cswStackPowerPortLinkStatus based on Integer32"""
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


_CswStackPowerPortLinkStatus_Type.__name__ = "Integer32"
_CswStackPowerPortLinkStatus_Object = MibTableColumn
cswStackPowerPortLinkStatus = _CswStackPowerPortLinkStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 3, 2, 1, 5),
    _CswStackPowerPortLinkStatus_Type()
)
cswStackPowerPortLinkStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswStackPowerPortLinkStatus.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerPortLinkStatus.setDescription("This object is used to describe the link status of the stack port. This object will have following valid values, up(1) : The port is connected and operational down(2): The port is either forced down or not connected")
_CswStackPowerPortOverCurrentThreshold_Type = Unsigned32
_CswStackPowerPortOverCurrentThreshold_Object = MibTableColumn
cswStackPowerPortOverCurrentThreshold = _CswStackPowerPortOverCurrentThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 3, 2, 1, 6),
    _CswStackPowerPortOverCurrentThreshold_Type()
)
cswStackPowerPortOverCurrentThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cswStackPowerPortOverCurrentThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerPortOverCurrentThreshold.setUnits("Amperes")
if mibBuilder.loadTexts:
    cswStackPowerPortOverCurrentThreshold.setDescription("This object is used to retrieve the over current threshold. The stack power cables are limited to carry current up to the limit retrieved by this object. The stack power cables would not be able to function properly if either the input or output current goes beyond the threshold retrieved by this object.")
_CswStackPowerPortName_Type = SnmpAdminString
_CswStackPowerPortName_Object = MibTableColumn
cswStackPowerPortName = _CswStackPowerPortName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 1, 3, 2, 1, 7),
    _CswStackPowerPortName_Type()
)
cswStackPowerPortName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cswStackPowerPortName.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerPortName.setDescription("This object specifies a unique name of the stack power port as shown on the face plate of the system. A zero-length string indicates no name is assigned.")
_CiscoStackWiseMIBConform_ObjectIdentity = ObjectIdentity
ciscoStackWiseMIBConform = _CiscoStackWiseMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 2)
)
_CswStackWiseMIBCompliances_ObjectIdentity = ObjectIdentity
cswStackWiseMIBCompliances = _CswStackWiseMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 2, 1)
)
_CswStackWiseMIBGroups_ObjectIdentity = ObjectIdentity
cswStackWiseMIBGroups = _CswStackWiseMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 2, 2)
)

# Managed Objects groups

cswStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 2, 2, 1)
)
cswStatusGroup.setObjects(
      *(("CISCO-STACKWISE-MIB", "cswMaxSwitchNum"),
        ("CISCO-STACKWISE-MIB", "cswMaxSwitchConfigPriority"),
        ("CISCO-STACKWISE-MIB", "cswRingRedundant"),
        ("CISCO-STACKWISE-MIB", "cswEnableStackNotifications"),
        ("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent"),
        ("CISCO-STACKWISE-MIB", "cswSwitchNumNextReload"),
        ("CISCO-STACKWISE-MIB", "cswSwitchRole"),
        ("CISCO-STACKWISE-MIB", "cswSwitchSwPriority"),
        ("CISCO-STACKWISE-MIB", "cswSwitchHwPriority"),
        ("CISCO-STACKWISE-MIB", "cswSwitchState"),
        ("CISCO-STACKWISE-MIB", "cswSwitchMacAddress"),
        ("CISCO-STACKWISE-MIB", "cswSwitchSoftwareImage"),
        ("CISCO-STACKWISE-MIB", "cswStackPortOperStatus"),
        ("CISCO-STACKWISE-MIB", "cswStackPortNeighbor"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerType"))
)
if mibBuilder.loadTexts:
    cswStatusGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cswStatusGroup.setDescription("A collection of objects that are used for control and status.")

cswStatusGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 2, 2, 3)
)
cswStatusGroupRev1.setObjects(
      *(("CISCO-STACKWISE-MIB", "cswMaxSwitchNum"),
        ("CISCO-STACKWISE-MIB", "cswMaxSwitchConfigPriority"),
        ("CISCO-STACKWISE-MIB", "cswRingRedundant"),
        ("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent"),
        ("CISCO-STACKWISE-MIB", "cswSwitchNumNextReload"),
        ("CISCO-STACKWISE-MIB", "cswSwitchRole"),
        ("CISCO-STACKWISE-MIB", "cswSwitchSwPriority"),
        ("CISCO-STACKWISE-MIB", "cswSwitchHwPriority"),
        ("CISCO-STACKWISE-MIB", "cswSwitchState"),
        ("CISCO-STACKWISE-MIB", "cswSwitchMacAddress"),
        ("CISCO-STACKWISE-MIB", "cswSwitchSoftwareImage"))
)
if mibBuilder.loadTexts:
    cswStatusGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cswStatusGroupRev1.setDescription("A collection of objects that are used for control and status.")

cswStackPowerStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 2, 2, 4)
)
cswStackPowerStatusGroup.setObjects(
      *(("CISCO-STACKWISE-MIB", "cswStackPowerMode"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerMasterMacAddress"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerMasterSwitchNum"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerNumMembers"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerType"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerName"))
)
if mibBuilder.loadTexts:
    cswStackPowerStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerStatusGroup.setDescription("A collection of stack power objects that are used for control and status of power stack.")

cswStackPowerSwitchStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 2, 2, 5)
)
cswStackPowerSwitchStatusGroup.setObjects(
      *(("CISCO-STACKWISE-MIB", "cswSwitchPowerBudget"),
        ("CISCO-STACKWISE-MIB", "cswSwitchPowerCommited"),
        ("CISCO-STACKWISE-MIB", "cswSwitchSystemPowerPriority"),
        ("CISCO-STACKWISE-MIB", "cswSwitchPoeDevicesLowPriority"),
        ("CISCO-STACKWISE-MIB", "cswSwitchPoeDevicesHighPriority"))
)
if mibBuilder.loadTexts:
    cswStackPowerSwitchStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerSwitchStatusGroup.setDescription("A collection of stack power objects that are used to track the stack power parameters of a switch.")

cswStackPowerPortStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 2, 2, 6)
)
cswStackPowerPortStatusGroup.setObjects(
      *(("CISCO-STACKWISE-MIB", "cswStackPowerPortOperStatus"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerPortNeighborMacAddress"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerPortNeighborSwitchNum"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerPortLinkStatus"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerPortOverCurrentThreshold"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerPortName"))
)
if mibBuilder.loadTexts:
    cswStackPowerPortStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerPortStatusGroup.setDescription("A collection of objects that are used for control and status of stack power ports.")

cswStackPowerEnableNotificationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 2, 2, 8)
)
cswStackPowerEnableNotificationGroup.setObjects(
    ("CISCO-STACKWISE-MIB", "cswEnableIndividualStackNotifications")
)
if mibBuilder.loadTexts:
    cswStackPowerEnableNotificationGroup.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerEnableNotificationGroup.setDescription("This group contains the notification enable objects for this MIB.")

cswStackPowerAllocatedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 2, 2, 10)
)
cswStackPowerAllocatedGroup.setObjects(
    ("CISCO-STACKWISE-MIB", "cswSwitchPowerAllocated")
)
if mibBuilder.loadTexts:
    cswStackPowerAllocatedGroup.setStatus("current")
if mibBuilder.loadTexts:
    cswStackPowerAllocatedGroup.setDescription("A collection of objects providing the stack power allocation information of a switch.")

cswStatusGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 2, 2, 11)
)
cswStatusGroupRev2.setObjects(
      *(("CISCO-STACKWISE-MIB", "cswMaxSwitchNum"),
        ("CISCO-STACKWISE-MIB", "cswMaxSwitchConfigPriority"),
        ("CISCO-STACKWISE-MIB", "cswRingRedundant"),
        ("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent"),
        ("CISCO-STACKWISE-MIB", "cswSwitchNumNextReload"),
        ("CISCO-STACKWISE-MIB", "cswSwitchRole"),
        ("CISCO-STACKWISE-MIB", "cswSwitchSwPriority"),
        ("CISCO-STACKWISE-MIB", "cswSwitchHwPriority"),
        ("CISCO-STACKWISE-MIB", "cswSwitchState"),
        ("CISCO-STACKWISE-MIB", "cswSwitchMacAddress"),
        ("CISCO-STACKWISE-MIB", "cswStackDomainNum"),
        ("CISCO-STACKWISE-MIB", "cswStackType"),
        ("CISCO-STACKWISE-MIB", "cswStackBandWidth"))
)
if mibBuilder.loadTexts:
    cswStatusGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cswStatusGroupRev2.setDescription("A collection of objects that are used for control and status.")

cswDistrStackLinkStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 2, 2, 12)
)
cswDistrStackLinkStatusGroup.setObjects(
    ("CISCO-STACKWISE-MIB", "cswDistrStackLinkBundleOperStatus")
)
if mibBuilder.loadTexts:
    cswDistrStackLinkStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    cswDistrStackLinkStatusGroup.setDescription("A collection object(s) for control and status of the distributed Stack Link.")

cswDistrStackPhyPortStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 2, 2, 13)
)
cswDistrStackPhyPortStatusGroup.setObjects(
      *(("CISCO-STACKWISE-MIB", "cswDistrStackPhyPort"),
        ("CISCO-STACKWISE-MIB", "cswDistrStackPhyPortOperStatus"),
        ("CISCO-STACKWISE-MIB", "cswDistrStackPhyPortNbr"),
        ("CISCO-STACKWISE-MIB", "cswDistrStackPhyPortNbrsw"))
)
if mibBuilder.loadTexts:
    cswDistrStackPhyPortStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    cswDistrStackPhyPortStatusGroup.setDescription("A collection of objects for control and status of the distributed stack port")


# Notification objects

cswStackPortChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 1)
)
cswStackPortChange.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-STACKWISE-MIB", "cswStackPortOperStatus"),
        ("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent"))
)
if mibBuilder.loadTexts:
    cswStackPortChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackPortChange.setDescription("This notification is generated when the state of a stack port has changed.")

cswStackNewMaster = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 2)
)
cswStackNewMaster.setObjects(
    ("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent")
)
if mibBuilder.loadTexts:
    cswStackNewMaster.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackNewMaster.setDescription("This notification is generated when a new master has been elected. The notification will contain the cswSwitchNumCurrent object to indicate the new master ID.")

cswStackMismatch = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 3)
)
cswStackMismatch.setObjects(
      *(("CISCO-STACKWISE-MIB", "cswSwitchState"),
        ("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent"))
)
if mibBuilder.loadTexts:
    cswStackMismatch.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackMismatch.setDescription("This notification is generated when a new member attempt to join the stack but was denied due to a mismatch. The cswSwitchState object will indicate the type of mismatch.")

cswStackRingRedundant = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 4)
)
cswStackRingRedundant.setObjects(
    ("CISCO-STACKWISE-MIB", "cswRingRedundant")
)
if mibBuilder.loadTexts:
    cswStackRingRedundant.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackRingRedundant.setDescription("This notification is generated when the redundancy of the ring has changed.")

cswStackNewMember = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 5)
)
cswStackNewMember.setObjects(
    ("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent")
)
if mibBuilder.loadTexts:
    cswStackNewMember.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackNewMember.setDescription("This notification is generated when a new member joins the stack.")

cswStackMemberRemoved = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 6)
)
cswStackMemberRemoved.setObjects(
    ("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent")
)
if mibBuilder.loadTexts:
    cswStackMemberRemoved.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackMemberRemoved.setDescription("This notification is generated when a member is removed from the stack.")

cswStackPowerPortLinkStatusChanged = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 7)
)
cswStackPowerPortLinkStatusChanged.setObjects(
      *(("CISCO-STACKWISE-MIB", "cswStackPowerPortLinkStatus"),
        ("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerPortName"))
)
if mibBuilder.loadTexts:
    cswStackPowerPortLinkStatusChanged.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackPowerPortLinkStatusChanged.setDescription("This notification is generated when the link status of a stack power port is changed from up to down or down to up. This notification is for informational purposes only and no action is required. cswStackPowerPortLinkStatus indicates link status of the stack power ports. cswSwitchNumCurrent indicates the switch number of the system. cswStackPowerPortName specifies a unique name of the stack power port as shown on the face plate of the system.")

cswStackPowerPortOperStatusChanged = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 8)
)
cswStackPowerPortOperStatusChanged.setObjects(
      *(("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerPortOperStatus"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerPortName"))
)
if mibBuilder.loadTexts:
    cswStackPowerPortOperStatusChanged.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackPowerPortOperStatusChanged.setDescription("This notification is generated when the operational status of a stack power port is changed from enabled to disabled or from disabled to enabled. This notification is for informational purposes only and no action is required. cswSwitchNumCurrent indicates the switch number of the system. cswStackPowerPortOperStatus indicates operational status of the stack power ports. cswStackPowerPortName specifies a unique name of the stack power port as shown on the face plate of the system.")

cswStackPowerVersionMismatch = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 9)
)
cswStackPowerVersionMismatch.setObjects(
    ("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent")
)
if mibBuilder.loadTexts:
    cswStackPowerVersionMismatch.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackPowerVersionMismatch.setDescription("This notification is generated when the major version of the stack power protocol is different from the other members of the power stack. Upon receiving this notification, the user should make sure that he/she is using the same software version on all the members of the same power stack. cswSwitchNumCurrent indicates the switch number of the system seeing the power stack version mismatch.")

cswStackPowerInvalidTopology = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 10)
)
cswStackPowerInvalidTopology.setObjects(
    ("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent")
)
if mibBuilder.loadTexts:
    cswStackPowerInvalidTopology.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackPowerInvalidTopology.setDescription("This notification is generated when an invalid stack power topology is discovered by a switch. cswSwitchNumCurrent indicates the switch number of the system where the invalid topology is discovered.")

cscwStackPowerBudgetWarrning = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 11)
)
cscwStackPowerBudgetWarrning.setObjects(
    ("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent")
)
if mibBuilder.loadTexts:
    cscwStackPowerBudgetWarrning.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cscwStackPowerBudgetWarrning.setDescription("This notification is generated when the switch power budget is more than 1000W above its power supplies rated power output. cswSwitchNumCurrent indicates the switch number of the system where the invalid power budget has been detected.")

cswStackPowerInvalidInputCurrent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 12)
)
cswStackPowerInvalidInputCurrent.setObjects(
      *(("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerPortOverCurrentThreshold"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerPortName"))
)
if mibBuilder.loadTexts:
    cswStackPowerInvalidInputCurrent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackPowerInvalidInputCurrent.setDescription("This notification is generated when the input current in the stack power cable is over the limit of the threshold retrieved by the agent through cswStackPowerPortOverCurrentThreshold object. Upon receiving this notification, the user should add a power supply to the system whose switch number is generated with this notification. cswSwitchNumCurrent indicates the switch number of the system. cswStackPowerPortOverCurrentThreshold indicates the over current threshold of power stack cables. cswStackPowerPortName specifies a unique name of the stack power port as shown on the face plate of the system.")

cswStackPowerInvalidOutputCurrent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 13)
)
cswStackPowerInvalidOutputCurrent.setObjects(
      *(("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerPortOverCurrentThreshold"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerPortName"))
)
if mibBuilder.loadTexts:
    cswStackPowerInvalidOutputCurrent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackPowerInvalidOutputCurrent.setDescription("This notification is generated when the output current in the stack power cable is over the limit of the threshold retrieved by the agent through cswStackPowerPortOverCurrentThreshold object. Upon receiving this notification, the user should remove a power supply from the system whose switch number is generated with this notification. cswSwitchNumCurrent indicates the switch number of the system. cswStackPowerPortOverCurrentThreshold indicates the over current threshold of power stack cables. cswStackPowerPortName specifies a unique name of the stack power port as shown on the face plate of the system.")

cswStackPowerUnderBudget = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 14)
)
cswStackPowerUnderBudget.setObjects(
    ("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent")
)
if mibBuilder.loadTexts:
    cswStackPowerUnderBudget.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackPowerUnderBudget.setDescription("This notification is generated when the switch's budget is less than maximum possible switch power consumption. cswSwitchNumCurrent indicates the switch number of the system that is running with the power budget less than the power consumption.")

cswStackPowerUnbalancedPowerSupplies = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 15)
)
cswStackPowerUnbalancedPowerSupplies.setObjects(
    ("CISCO-STACKWISE-MIB", "cswStackPowerName")
)
if mibBuilder.loadTexts:
    cswStackPowerUnbalancedPowerSupplies.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackPowerUnbalancedPowerSupplies.setDescription("This notification is generated when the switch has no power supply but another switch in the same stack has more than one power supplies. cswStackPowerName specifies a unique name of the power stack where the unbalanced power supplies are detected.")

cswStackPowerInsufficientPower = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 16)
)
cswStackPowerInsufficientPower.setObjects(
    ("CISCO-STACKWISE-MIB", "cswStackPowerName")
)
if mibBuilder.loadTexts:
    cswStackPowerInsufficientPower.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackPowerInsufficientPower.setDescription("This notification is generated when the switch's power stack does not have enough power to bring up all the switches in the power stack. cswStackPowerName specifies a unique name of the power stack where insufficient power condition is detected.")

cswStackPowerPriorityConflict = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 17)
)
cswStackPowerPriorityConflict.setObjects(
    ("CISCO-STACKWISE-MIB", "cswStackPowerName")
)
if mibBuilder.loadTexts:
    cswStackPowerPriorityConflict.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackPowerPriorityConflict.setDescription("This notification is generated when the switch's power priorities are conflicting with power priorities of another switch in the same power stack. cswStackPowerPortName specifies the unique name of the power stack where the conflicting power priorities are detected.")

cswStackPowerUnderVoltage = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 18)
)
cswStackPowerUnderVoltage.setObjects(
    ("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent")
)
if mibBuilder.loadTexts:
    cswStackPowerUnderVoltage.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackPowerUnderVoltage.setDescription("This notification is generated when the switch had an under voltage condition on last boot up. cswSwitchNumCurrent indicates the switch number of the system that was forced down with the under voltage condition.")

cswStackPowerGLS = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 19)
)
cswStackPowerGLS.setObjects(
    ("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent")
)
if mibBuilder.loadTexts:
    cswStackPowerGLS.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackPowerGLS.setDescription("This notification is generated when the switch had to shed loads based on a sustained over load (SOC) condition. cswSwitchNumCurrent indicates the switch number of the system that goes through graceful load shedding.")

cswStackPowerILS = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 20)
)
cswStackPowerILS.setObjects(
    ("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent")
)
if mibBuilder.loadTexts:
    cswStackPowerILS.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackPowerILS.setDescription("This notification is generated when the switch had to shed loads based on power supply fail condition. cswSwitchNumCurrent indicates the switch number of the system that goes through immediate load shedding.")

cswStackPowerSRLS = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 21)
)
cswStackPowerSRLS.setObjects(
    ("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent")
)
if mibBuilder.loadTexts:
    cswStackPowerSRLS.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackPowerSRLS.setDescription("This notification is generated when the switch had to shed loads based on loss of a system in ring topology. cswSwitchNumCurrent indicates the switch number of the system that detects the loss of system in ring topology.")

cswStackPowerSSLS = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 22)
)
cswStackPowerSSLS.setObjects(
    ("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent")
)
if mibBuilder.loadTexts:
    cswStackPowerSSLS.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackPowerSSLS.setDescription("This notification is generated when the switch had to shed loads based on loss of a system in star topology. cswSwitchNumCurrent indicates the switch number of the system that detects the loss of system in star topology.")

cswStackMemberToBeReloadedForUpgrade = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 0, 0, 23)
)
cswStackMemberToBeReloadedForUpgrade.setObjects(
    ("CISCO-STACKWISE-MIB", "cswSwitchNumCurrent")
)
if mibBuilder.loadTexts:
    cswStackMemberToBeReloadedForUpgrade.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackMemberToBeReloadedForUpgrade.setDescription("This notification is generated when a member is to be reloaded for upgrade.")


# Notifications groups

cswNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 2, 2, 2)
)
cswNotificationGroup.setObjects(
      *(("CISCO-STACKWISE-MIB", "cswStackPortChange"),
        ("CISCO-STACKWISE-MIB", "cswStackNewMaster"),
        ("CISCO-STACKWISE-MIB", "cswStackMismatch"),
        ("CISCO-STACKWISE-MIB", "cswStackRingRedundant"),
        ("CISCO-STACKWISE-MIB", "cswStackNewMember"),
        ("CISCO-STACKWISE-MIB", "cswStackMemberRemoved"))
)
if mibBuilder.loadTexts:
    cswNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswNotificationGroup.setDescription("A collection of notifications that are required.")

cswStackPowerNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 2, 2, 7)
)
cswStackPowerNotificationGroup.setObjects(
      *(("CISCO-STACKWISE-MIB", "cswStackPowerPortLinkStatusChanged"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerPortOperStatusChanged"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerVersionMismatch"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerInvalidTopology"),
        ("CISCO-STACKWISE-MIB", "cscwStackPowerBudgetWarrning"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerInvalidInputCurrent"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerInvalidOutputCurrent"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerUnderBudget"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerUnbalancedPowerSupplies"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerInsufficientPower"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerPriorityConflict"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerUnderVoltage"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerGLS"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerILS"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerSRLS"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerSSLS"))
)
if mibBuilder.loadTexts:
    cswStackPowerNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackPowerNotificationGroup.setDescription("A collection of notifications that are triggered whenever there is either a change in stack power object or an error is encountered.")

cswNotificationGroupSup1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 2, 2, 9)
)
cswNotificationGroupSup1.setObjects(
    ("CISCO-STACKWISE-MIB", "cswStackMemberToBeReloadedForUpgrade")
)
if mibBuilder.loadTexts:
    cswNotificationGroupSup1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswNotificationGroupSup1.setDescription("Additional notification required for data stack.")


# Agent capabilities


# Module compliance

cswStackWiseMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 2, 1, 1)
)
cswStackWiseMIBCompliance.setObjects(
      *(("CISCO-STACKWISE-MIB", "cswStatusGroup"),
        ("CISCO-STACKWISE-MIB", "cswNotificationGroup"))
)
if mibBuilder.loadTexts:
    cswStackWiseMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cswStackWiseMIBCompliance.setDescription("The compliance statement for entities that implement the CISCO-STACKWISE-MIB.")

cswStackWiseMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 2, 1, 2)
)
cswStackWiseMIBComplianceRev1.setObjects(
      *(("CISCO-STACKWISE-MIB", "cswNotificationGroup"),
        ("CISCO-STACKWISE-MIB", "cswStatusGroupRev1"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerEnableNotificationGroup"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerStatusGroup"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerSwitchStatusGroup"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerPortStatusGroup"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerNotificationGroup"))
)
if mibBuilder.loadTexts:
    cswStackWiseMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cswStackWiseMIBComplianceRev1.setDescription("The compliance statements for entities described in CISCO-STACKWISE-MIB. Stack Power entities are added in this revision.")

cswStackWiseMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 2, 1, 3)
)
cswStackWiseMIBComplianceRev2.setObjects(
      *(("CISCO-STACKWISE-MIB", "cswNotificationGroup"),
        ("CISCO-STACKWISE-MIB", "cswNotificationGroupSup1"),
        ("CISCO-STACKWISE-MIB", "cswStatusGroupRev1"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerEnableNotificationGroup"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerStatusGroup"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerSwitchStatusGroup"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerPortStatusGroup"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerNotificationGroup"))
)
if mibBuilder.loadTexts:
    cswStackWiseMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cswStackWiseMIBComplianceRev2.setDescription("The compliance statements for entities described in CISCO-STACKWISE-MIB. Stack Power entities are added in this revision.")

cswStackWiseMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 2, 1, 4)
)
cswStackWiseMIBComplianceRev3.setObjects(
      *(("CISCO-STACKWISE-MIB", "cswNotificationGroup"),
        ("CISCO-STACKWISE-MIB", "cswNotificationGroupSup1"),
        ("CISCO-STACKWISE-MIB", "cswStatusGroupRev1"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerEnableNotificationGroup"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerStatusGroup"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerSwitchStatusGroup"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerPortStatusGroup"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerNotificationGroup"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerAllocatedGroup"))
)
if mibBuilder.loadTexts:
    cswStackWiseMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cswStackWiseMIBComplianceRev3.setDescription("The compliance statements for entities described in CISCO-STACKWISE-MIB. Stack Power entities are added in this revision.")

cswStackWiseMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 500, 2, 1, 5)
)
cswStackWiseMIBComplianceRev4.setObjects(
      *(("CISCO-STACKWISE-MIB", "cswNotificationGroup"),
        ("CISCO-STACKWISE-MIB", "cswNotificationGroupSup1"),
        ("CISCO-STACKWISE-MIB", "cswStatusGroupRev2"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerEnableNotificationGroup"),
        ("CISCO-STACKWISE-MIB", "cswDistrStackLinkStatusGroup"),
        ("CISCO-STACKWISE-MIB", "cswDistrStackPhyPortStatusGroup"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerStatusGroup"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerSwitchStatusGroup"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerPortStatusGroup"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerNotificationGroup"),
        ("CISCO-STACKWISE-MIB", "cswStackPowerAllocatedGroup"))
)
if mibBuilder.loadTexts:
    cswStackWiseMIBComplianceRev4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cswStackWiseMIBComplianceRev4.setDescription("The compliance statements for entities described in CISCO-STACKWISE-MIB. Stack Global entities are added in this revision.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-STACKWISE-MIB",
    **{"CswPowerStackMode": CswPowerStackMode,
       "CswPowerStackType": CswPowerStackType,
       "CswSwitchNumber": CswSwitchNumber,
       "CswSwitchNumberOrZero": CswSwitchNumberOrZero,
       "CswSwitchPriority": CswSwitchPriority,
       "ciscoStackWiseMIB": ciscoStackWiseMIB,
       "ciscoStackWiseMIBNotifs": ciscoStackWiseMIBNotifs,
       "cswMIBNotifications": cswMIBNotifications,
       "cswStackPortChange": cswStackPortChange,
       "cswStackNewMaster": cswStackNewMaster,
       "cswStackMismatch": cswStackMismatch,
       "cswStackRingRedundant": cswStackRingRedundant,
       "cswStackNewMember": cswStackNewMember,
       "cswStackMemberRemoved": cswStackMemberRemoved,
       "cswStackPowerPortLinkStatusChanged": cswStackPowerPortLinkStatusChanged,
       "cswStackPowerPortOperStatusChanged": cswStackPowerPortOperStatusChanged,
       "cswStackPowerVersionMismatch": cswStackPowerVersionMismatch,
       "cswStackPowerInvalidTopology": cswStackPowerInvalidTopology,
       "cscwStackPowerBudgetWarrning": cscwStackPowerBudgetWarrning,
       "cswStackPowerInvalidInputCurrent": cswStackPowerInvalidInputCurrent,
       "cswStackPowerInvalidOutputCurrent": cswStackPowerInvalidOutputCurrent,
       "cswStackPowerUnderBudget": cswStackPowerUnderBudget,
       "cswStackPowerUnbalancedPowerSupplies": cswStackPowerUnbalancedPowerSupplies,
       "cswStackPowerInsufficientPower": cswStackPowerInsufficientPower,
       "cswStackPowerPriorityConflict": cswStackPowerPriorityConflict,
       "cswStackPowerUnderVoltage": cswStackPowerUnderVoltage,
       "cswStackPowerGLS": cswStackPowerGLS,
       "cswStackPowerILS": cswStackPowerILS,
       "cswStackPowerSRLS": cswStackPowerSRLS,
       "cswStackPowerSSLS": cswStackPowerSSLS,
       "cswStackMemberToBeReloadedForUpgrade": cswStackMemberToBeReloadedForUpgrade,
       "ciscoStackWiseMIBObjects": ciscoStackWiseMIBObjects,
       "cswGlobals": cswGlobals,
       "cswMaxSwitchNum": cswMaxSwitchNum,
       "cswMaxSwitchConfigPriority": cswMaxSwitchConfigPriority,
       "cswRingRedundant": cswRingRedundant,
       "cswEnableStackNotifications": cswEnableStackNotifications,
       "cswEnableIndividualStackNotifications": cswEnableIndividualStackNotifications,
       "cswStackDomainNum": cswStackDomainNum,
       "cswStackType": cswStackType,
       "cswStackBandWidth": cswStackBandWidth,
       "cswStackInfo": cswStackInfo,
       "cswSwitchInfoTable": cswSwitchInfoTable,
       "cswSwitchInfoEntry": cswSwitchInfoEntry,
       "cswSwitchNumCurrent": cswSwitchNumCurrent,
       "cswSwitchNumNextReload": cswSwitchNumNextReload,
       "cswSwitchRole": cswSwitchRole,
       "cswSwitchSwPriority": cswSwitchSwPriority,
       "cswSwitchHwPriority": cswSwitchHwPriority,
       "cswSwitchState": cswSwitchState,
       "cswSwitchMacAddress": cswSwitchMacAddress,
       "cswSwitchSoftwareImage": cswSwitchSoftwareImage,
       "cswSwitchPowerBudget": cswSwitchPowerBudget,
       "cswSwitchPowerCommited": cswSwitchPowerCommited,
       "cswSwitchSystemPowerPriority": cswSwitchSystemPowerPriority,
       "cswSwitchPoeDevicesLowPriority": cswSwitchPoeDevicesLowPriority,
       "cswSwitchPoeDevicesHighPriority": cswSwitchPoeDevicesHighPriority,
       "cswSwitchPowerAllocated": cswSwitchPowerAllocated,
       "cswStackPortInfoTable": cswStackPortInfoTable,
       "cswStackPortInfoEntry": cswStackPortInfoEntry,
       "cswStackPortOperStatus": cswStackPortOperStatus,
       "cswStackPortNeighbor": cswStackPortNeighbor,
       "cswDistrStackLinkInfoTable": cswDistrStackLinkInfoTable,
       "cswDistrStackLinkInfoEntry": cswDistrStackLinkInfoEntry,
       "cswDSLindex": cswDSLindex,
       "cswDistrStackLinkBundleOperStatus": cswDistrStackLinkBundleOperStatus,
       "cswDistrStackPhyPortInfoTable": cswDistrStackPhyPortInfoTable,
       "cswDistrStackPhyPortInfoEntry": cswDistrStackPhyPortInfoEntry,
       "cswDistrStackPhyPort": cswDistrStackPhyPort,
       "cswDistrStackPhyPortOperStatus": cswDistrStackPhyPortOperStatus,
       "cswDistrStackPhyPortNbr": cswDistrStackPhyPortNbr,
       "cswDistrStackPhyPortNbrsw": cswDistrStackPhyPortNbrsw,
       "cswStackPowerInfo": cswStackPowerInfo,
       "cswStackPowerInfoTable": cswStackPowerInfoTable,
       "cswStackPowerInfoEntry": cswStackPowerInfoEntry,
       "cswStackPowerStackNumber": cswStackPowerStackNumber,
       "cswStackPowerMode": cswStackPowerMode,
       "cswStackPowerMasterMacAddress": cswStackPowerMasterMacAddress,
       "cswStackPowerMasterSwitchNum": cswStackPowerMasterSwitchNum,
       "cswStackPowerNumMembers": cswStackPowerNumMembers,
       "cswStackPowerType": cswStackPowerType,
       "cswStackPowerName": cswStackPowerName,
       "cswStackPowerPortInfoTable": cswStackPowerPortInfoTable,
       "cswStackPowerPortInfoEntry": cswStackPowerPortInfoEntry,
       "cswStackPowerPortIndex": cswStackPowerPortIndex,
       "cswStackPowerPortOperStatus": cswStackPowerPortOperStatus,
       "cswStackPowerPortNeighborMacAddress": cswStackPowerPortNeighborMacAddress,
       "cswStackPowerPortNeighborSwitchNum": cswStackPowerPortNeighborSwitchNum,
       "cswStackPowerPortLinkStatus": cswStackPowerPortLinkStatus,
       "cswStackPowerPortOverCurrentThreshold": cswStackPowerPortOverCurrentThreshold,
       "cswStackPowerPortName": cswStackPowerPortName,
       "ciscoStackWiseMIBConform": ciscoStackWiseMIBConform,
       "cswStackWiseMIBCompliances": cswStackWiseMIBCompliances,
       "cswStackWiseMIBCompliance": cswStackWiseMIBCompliance,
       "cswStackWiseMIBComplianceRev1": cswStackWiseMIBComplianceRev1,
       "cswStackWiseMIBComplianceRev2": cswStackWiseMIBComplianceRev2,
       "cswStackWiseMIBComplianceRev3": cswStackWiseMIBComplianceRev3,
       "cswStackWiseMIBComplianceRev4": cswStackWiseMIBComplianceRev4,
       "cswStackWiseMIBGroups": cswStackWiseMIBGroups,
       "cswStatusGroup": cswStatusGroup,
       "cswNotificationGroup": cswNotificationGroup,
       "cswStatusGroupRev1": cswStatusGroupRev1,
       "cswStackPowerStatusGroup": cswStackPowerStatusGroup,
       "cswStackPowerSwitchStatusGroup": cswStackPowerSwitchStatusGroup,
       "cswStackPowerPortStatusGroup": cswStackPowerPortStatusGroup,
       "cswStackPowerNotificationGroup": cswStackPowerNotificationGroup,
       "cswStackPowerEnableNotificationGroup": cswStackPowerEnableNotificationGroup,
       "cswNotificationGroupSup1": cswNotificationGroupSup1,
       "cswStackPowerAllocatedGroup": cswStackPowerAllocatedGroup,
       "cswStatusGroupRev2": cswStatusGroupRev2,
       "cswDistrStackLinkStatusGroup": cswDistrStackLinkStatusGroup,
       "cswDistrStackPhyPortStatusGroup": cswDistrStackPhyPortStatusGroup}
)
