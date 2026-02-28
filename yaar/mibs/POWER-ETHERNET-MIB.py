# SNMP MIB module (POWER-ETHERNET-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\POWER-ETHERNET-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:57:30 2026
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
    "TimeTicks",
    "Unsigned32",
    "iso",
    "mib-2")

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

powerEthernetMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 105)
)
if mibBuilder.loadTexts:
    powerEthernetMIB.setRevisions(
        ("2003-11-24 00:00",)
    )
if mibBuilder.loadTexts:
    powerEthernetMIB.setLastUpdated("200311240000Z")
if mibBuilder.loadTexts:
    powerEthernetMIB.setOrganization("IETF Ethernet Interfaces and Hub MIB Working Group")
if mibBuilder.loadTexts:
    powerEthernetMIB.setContactInfo(" WG Charter: http://www.ietf.org/html.charters/hubmib-charter.html Mailing lists: General Discussion: hubmib@ietf.org To Subscribe: hubmib-requests@ietf.org In Body: subscribe your_email_address Chair: Dan Romascanu Avaya Tel: +972-3-645-8414 Email: dromasca@avaya.com Editor: Avi Berger PowerDsine Inc. Tel: 972-9-7755100 Ext 307 Fax: 972-9-7755120 E-mail: avib@PowerDsine.com ")
if mibBuilder.loadTexts:
    powerEthernetMIB.setDescription("The MIB module for managing Power Source Equipment (PSE) working according to the IEEE 802.af Powered Ethernet (DTE Power via MDI) standard. The following terms are used throughout this MIB module. For complete formal definitions, the IEEE 802.3 standards should be consulted wherever possible: Group - A recommended, but optional, entity defined by the IEEE 802.3 management standard, in order to support a modular numbering scheme. The classical example allows an implementor to represent field-replaceable units as groups of ports, with the port numbering matching the modular hardware implementation. Port - This entity identifies the port within the group for which this entry contains information. The numbering scheme for ports is implementation specific. Copyright (c) The Internet Society (2003). This version of this MIB module is part of RFC 3621; See the RFC itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_PethNotifications_ObjectIdentity = ObjectIdentity
pethNotifications = _PethNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 105, 0)
)
_PethObjects_ObjectIdentity = ObjectIdentity
pethObjects = _PethObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 105, 1)
)
_PethPsePortTable_Object = MibTable
pethPsePortTable = _PethPsePortTable_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 1)
)
if mibBuilder.loadTexts:
    pethPsePortTable.setStatus("current")
if mibBuilder.loadTexts:
    pethPsePortTable.setDescription("A table of objects that display and control the power characteristics of power Ethernet ports on a Power Source Entity (PSE) device. This group will be implemented in managed power Ethernet switches and mid-span devices. Values of all read-write objects in this table are persistent at restart/reboot.")
_PethPsePortEntry_Object = MibTableRow
pethPsePortEntry = _PethPsePortEntry_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 1, 1)
)
pethPsePortEntry.setIndexNames(
    (0, "POWER-ETHERNET-MIB", "pethPsePortGroupIndex"),
    (0, "POWER-ETHERNET-MIB", "pethPsePortIndex"),
)
if mibBuilder.loadTexts:
    pethPsePortEntry.setStatus("current")
if mibBuilder.loadTexts:
    pethPsePortEntry.setDescription("A set of objects that display and control the power characteristics of a power Ethernet PSE port.")


class _PethPsePortGroupIndex_Type(Integer32):
    """Custom type pethPsePortGroupIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_PethPsePortGroupIndex_Type.__name__ = "Integer32"
_PethPsePortGroupIndex_Object = MibTableColumn
pethPsePortGroupIndex = _PethPsePortGroupIndex_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 1, 1, 1),
    _PethPsePortGroupIndex_Type()
)
pethPsePortGroupIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pethPsePortGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    pethPsePortGroupIndex.setDescription("This variable uniquely identifies the group containing the port to which a power Ethernet PSE is connected. Group means box in the stack, module in a rack and the value 1 MUST be used for non-modular devices. Furthermore, the same value MUST be used in this variable, pethMainPseGroupIndex, and pethNotificationControlGroupIndex to refer to a given box in a stack or module in the rack.")


class _PethPsePortIndex_Type(Integer32):
    """Custom type pethPsePortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_PethPsePortIndex_Type.__name__ = "Integer32"
_PethPsePortIndex_Object = MibTableColumn
pethPsePortIndex = _PethPsePortIndex_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 1, 1, 2),
    _PethPsePortIndex_Type()
)
pethPsePortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pethPsePortIndex.setStatus("current")
if mibBuilder.loadTexts:
    pethPsePortIndex.setDescription("This variable uniquely identifies the power Ethernet PSE port within group pethPsePortGroupIndex to which the power Ethernet PSE entry is connected.")
_PethPsePortAdminEnable_Type = TruthValue
_PethPsePortAdminEnable_Object = MibTableColumn
pethPsePortAdminEnable = _PethPsePortAdminEnable_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 1, 1, 3),
    _PethPsePortAdminEnable_Type()
)
pethPsePortAdminEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pethPsePortAdminEnable.setStatus("current")
if mibBuilder.loadTexts:
    pethPsePortAdminEnable.setReference("IEEE Std 802.3af Section 30.9.1.1.2 aPSEAdminState")
if mibBuilder.loadTexts:
    pethPsePortAdminEnable.setDescription("true (1) An interface which can provide the PSE functions. false(2) The interface will act as it would if it had no PSE function.")
_PethPsePortPowerPairsControlAbility_Type = TruthValue
_PethPsePortPowerPairsControlAbility_Object = MibTableColumn
pethPsePortPowerPairsControlAbility = _PethPsePortPowerPairsControlAbility_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 1, 1, 4),
    _PethPsePortPowerPairsControlAbility_Type()
)
pethPsePortPowerPairsControlAbility.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pethPsePortPowerPairsControlAbility.setStatus("current")
if mibBuilder.loadTexts:
    pethPsePortPowerPairsControlAbility.setReference("IEEE Std 802.3af Section 30.9.1.1.3 aPSEPowerPairsControlAbility")
if mibBuilder.loadTexts:
    pethPsePortPowerPairsControlAbility.setDescription("Describes the capability of controlling the power pairs functionality to switch pins for sourcing power. The value true indicate that the device has the capability to control the power pairs. When false the PSE Pinout Alternative used cannot be controlled through the PethPsePortAdminEnable attribute.")


class _PethPsePortPowerPairs_Type(Integer32):
    """Custom type pethPsePortPowerPairs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("signal", 1),
          ("spare", 2))
    )


_PethPsePortPowerPairs_Type.__name__ = "Integer32"
_PethPsePortPowerPairs_Object = MibTableColumn
pethPsePortPowerPairs = _PethPsePortPowerPairs_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 1, 1, 5),
    _PethPsePortPowerPairs_Type()
)
pethPsePortPowerPairs.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pethPsePortPowerPairs.setStatus("current")
if mibBuilder.loadTexts:
    pethPsePortPowerPairs.setReference("IEEE Std 802.3af Section 30.9.1.1.4 aPSEPowerPairs")
if mibBuilder.loadTexts:
    pethPsePortPowerPairs.setDescription("Describes or controls the pairs in use. If the value of pethPsePortPowerPairsControl is true, this object is writable. A value of signal(1) means that the signal pairs only are in use. A value of spare(2) means that the spare pairs only are in use.")


class _PethPsePortDetectionStatus_Type(Integer32):
    """Custom type pethPsePortDetectionStatus based on Integer32"""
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
        *(("disabled", 1),
          ("searching", 2),
          ("deliveringPower", 3),
          ("fault", 4),
          ("test", 5),
          ("otherFault", 6))
    )


_PethPsePortDetectionStatus_Type.__name__ = "Integer32"
_PethPsePortDetectionStatus_Object = MibTableColumn
pethPsePortDetectionStatus = _PethPsePortDetectionStatus_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 1, 1, 6),
    _PethPsePortDetectionStatus_Type()
)
pethPsePortDetectionStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pethPsePortDetectionStatus.setStatus("current")
if mibBuilder.loadTexts:
    pethPsePortDetectionStatus.setReference("IEEE Std 802.3af Section 30.9.1.1.5 aPSEPowerDetectionStatus")
if mibBuilder.loadTexts:
    pethPsePortDetectionStatus.setDescription("Describes the operational status of the port PD detection. A value of disabled(1)- indicates that the PSE State diagram is in the state DISABLED. A value of deliveringPower(3) - indicates that the PSE State diagram is in the state POWER_ON for a duration greater than tlim max (see IEEE Std 802.3af Table 33-5 tlim). A value of fault(4) - indicates that the PSE State diagram is in the state TEST_ERROR. A value of test(5) - indicates that the PSE State diagram is in the state TEST_MODE. A value of otherFault(6) - indicates that the PSE State diagram is in the state IDLE due to the variable error_conditions. A value of searching(2)- indicates the PSE State diagram is in a state other than those listed above.")


class _PethPsePortPowerPriority_Type(Integer32):
    """Custom type pethPsePortPowerPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("critical", 1),
          ("high", 2),
          ("low", 3))
    )


_PethPsePortPowerPriority_Type.__name__ = "Integer32"
_PethPsePortPowerPriority_Object = MibTableColumn
pethPsePortPowerPriority = _PethPsePortPowerPriority_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 1, 1, 7),
    _PethPsePortPowerPriority_Type()
)
pethPsePortPowerPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pethPsePortPowerPriority.setStatus("current")
if mibBuilder.loadTexts:
    pethPsePortPowerPriority.setDescription("This object controls the priority of the port from the point of view of a power management algorithm. The priority that is set by this variable could be used by a control mechanism that prevents over current situations by disconnecting first ports with lower power priority. Ports that connect devices critical to the operation of the network - like the E911 telephones ports - should be set to higher priority.")
_PethPsePortMPSAbsentCounter_Type = Counter32
_PethPsePortMPSAbsentCounter_Object = MibTableColumn
pethPsePortMPSAbsentCounter = _PethPsePortMPSAbsentCounter_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 1, 1, 8),
    _PethPsePortMPSAbsentCounter_Type()
)
pethPsePortMPSAbsentCounter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pethPsePortMPSAbsentCounter.setStatus("current")
if mibBuilder.loadTexts:
    pethPsePortMPSAbsentCounter.setReference("IEEE Std 802.3af Section 30.9.1.1.11 aPSEMPSAbsentCounter")
if mibBuilder.loadTexts:
    pethPsePortMPSAbsentCounter.setDescription("This counter is incremented when the PSE state diagram transitions directly from the state POWER_ON to the state IDLE due to tmpdo_timer_done being asserted.")
_PethPsePortType_Type = SnmpAdminString
_PethPsePortType_Object = MibTableColumn
pethPsePortType = _PethPsePortType_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 1, 1, 9),
    _PethPsePortType_Type()
)
pethPsePortType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pethPsePortType.setStatus("current")
if mibBuilder.loadTexts:
    pethPsePortType.setDescription("A manager will set the value of this variable to indicate the type of powered device that is connected to the port. The default value supplied by the agent if no value has ever been set should be a zero-length octet string.")


class _PethPsePortPowerClassifications_Type(Integer32):
    """Custom type pethPsePortPowerClassifications based on Integer32"""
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
        *(("class0", 1),
          ("class1", 2),
          ("class2", 3),
          ("class3", 4),
          ("class4", 5))
    )


_PethPsePortPowerClassifications_Type.__name__ = "Integer32"
_PethPsePortPowerClassifications_Object = MibTableColumn
pethPsePortPowerClassifications = _PethPsePortPowerClassifications_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 1, 1, 10),
    _PethPsePortPowerClassifications_Type()
)
pethPsePortPowerClassifications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pethPsePortPowerClassifications.setStatus("current")
if mibBuilder.loadTexts:
    pethPsePortPowerClassifications.setReference("IEEE Std 802.3af Section 30.9.1.1.6 aPSEPowerClassification")
if mibBuilder.loadTexts:
    pethPsePortPowerClassifications.setDescription("Classification is a way to tag different terminals on the Power over LAN network according to their power consumption. Devices such as IP telephones, WLAN access points and others, will be classified according to their power requirements. The meaning of the classification labels is defined in the IEEE specification. This variable is valid only while a PD is being powered, that is, while the attribute pethPsePortDetectionStatus is reporting the enumeration deliveringPower.")
_PethPsePortInvalidSignatureCounter_Type = Counter32
_PethPsePortInvalidSignatureCounter_Object = MibTableColumn
pethPsePortInvalidSignatureCounter = _PethPsePortInvalidSignatureCounter_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 1, 1, 11),
    _PethPsePortInvalidSignatureCounter_Type()
)
pethPsePortInvalidSignatureCounter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pethPsePortInvalidSignatureCounter.setStatus("current")
if mibBuilder.loadTexts:
    pethPsePortInvalidSignatureCounter.setReference("IEEE Std 802.3af Section 30.9.1.1.7 aPSEInvalidSignatureCounter")
if mibBuilder.loadTexts:
    pethPsePortInvalidSignatureCounter.setDescription("This counter is incremented when the PSE state diagram enters the state SIGNATURE_INVALID.")
_PethPsePortPowerDeniedCounter_Type = Counter32
_PethPsePortPowerDeniedCounter_Object = MibTableColumn
pethPsePortPowerDeniedCounter = _PethPsePortPowerDeniedCounter_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 1, 1, 12),
    _PethPsePortPowerDeniedCounter_Type()
)
pethPsePortPowerDeniedCounter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pethPsePortPowerDeniedCounter.setStatus("current")
if mibBuilder.loadTexts:
    pethPsePortPowerDeniedCounter.setReference("IEEE Std 802.3af Section 30.9.1.1.8 aPSEPowerDeniedCounter")
if mibBuilder.loadTexts:
    pethPsePortPowerDeniedCounter.setDescription("This counter is incremented when the PSE state diagram enters the state POWER_DENIED.")
_PethPsePortOverLoadCounter_Type = Counter32
_PethPsePortOverLoadCounter_Object = MibTableColumn
pethPsePortOverLoadCounter = _PethPsePortOverLoadCounter_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 1, 1, 13),
    _PethPsePortOverLoadCounter_Type()
)
pethPsePortOverLoadCounter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pethPsePortOverLoadCounter.setStatus("current")
if mibBuilder.loadTexts:
    pethPsePortOverLoadCounter.setReference("IEEE Std 802.3af Section 30.9.1.1.9 aPSEOverLoadCounter")
if mibBuilder.loadTexts:
    pethPsePortOverLoadCounter.setDescription("This counter is incremented when the PSE state diagram enters the state ERROR_DELAY_OVER.")
_PethPsePortShortCounter_Type = Counter32
_PethPsePortShortCounter_Object = MibTableColumn
pethPsePortShortCounter = _PethPsePortShortCounter_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 1, 1, 14),
    _PethPsePortShortCounter_Type()
)
pethPsePortShortCounter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pethPsePortShortCounter.setStatus("current")
if mibBuilder.loadTexts:
    pethPsePortShortCounter.setReference("IEEE Std 802.3af Section 30.9.1.1.10 aPSEShortCounter")
if mibBuilder.loadTexts:
    pethPsePortShortCounter.setDescription("This counter is incremented when the PSE state diagram enters the state ERROR_DELAY_SHORT.")
_PethMainPseObjects_ObjectIdentity = ObjectIdentity
pethMainPseObjects = _PethMainPseObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 105, 1, 3)
)
_PethMainPseTable_Object = MibTable
pethMainPseTable = _PethMainPseTable_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 3, 1)
)
if mibBuilder.loadTexts:
    pethMainPseTable.setStatus("current")
if mibBuilder.loadTexts:
    pethMainPseTable.setDescription("A table of objects that display and control attributes of the main power source in a PSE device. Ethernet switches are one example of boxes that would support these objects. Values of all read-write objects in this table are persistent at restart/reboot.")
_PethMainPseEntry_Object = MibTableRow
pethMainPseEntry = _PethMainPseEntry_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 3, 1, 1)
)
pethMainPseEntry.setIndexNames(
    (0, "POWER-ETHERNET-MIB", "pethMainPseGroupIndex"),
)
if mibBuilder.loadTexts:
    pethMainPseEntry.setStatus("current")
if mibBuilder.loadTexts:
    pethMainPseEntry.setDescription("A set of objects that display and control the Main power of a PSE. ")


class _PethMainPseGroupIndex_Type(Integer32):
    """Custom type pethMainPseGroupIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_PethMainPseGroupIndex_Type.__name__ = "Integer32"
_PethMainPseGroupIndex_Object = MibTableColumn
pethMainPseGroupIndex = _PethMainPseGroupIndex_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 3, 1, 1, 1),
    _PethMainPseGroupIndex_Type()
)
pethMainPseGroupIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pethMainPseGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    pethMainPseGroupIndex.setDescription("This variable uniquely identifies the group to which power Ethernet PSE is connected. Group means (box in the stack, module in a rack) and the value 1 MUST be used for non-modular devices. Furthermore, the same value MUST be used in this variable, pethPsePortGroupIndex, and pethNotificationControlGroupIndex to refer to a given box in a stack or module in a rack.")


class _PethMainPsePower_Type(Gauge32):
    """Custom type pethMainPsePower based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_PethMainPsePower_Type.__name__ = "Gauge32"
_PethMainPsePower_Object = MibTableColumn
pethMainPsePower = _PethMainPsePower_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 3, 1, 1, 2),
    _PethMainPsePower_Type()
)
pethMainPsePower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pethMainPsePower.setStatus("current")
if mibBuilder.loadTexts:
    pethMainPsePower.setUnits("Watts")
if mibBuilder.loadTexts:
    pethMainPsePower.setDescription("The nominal power of the PSE expressed in Watts.")


class _PethMainPseOperStatus_Type(Integer32):
    """Custom type pethMainPseOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("on", 1),
          ("off", 2),
          ("faulty", 3))
    )


_PethMainPseOperStatus_Type.__name__ = "Integer32"
_PethMainPseOperStatus_Object = MibTableColumn
pethMainPseOperStatus = _PethMainPseOperStatus_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 3, 1, 1, 3),
    _PethMainPseOperStatus_Type()
)
pethMainPseOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pethMainPseOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    pethMainPseOperStatus.setDescription("The operational status of the main PSE.")
_PethMainPseConsumptionPower_Type = Gauge32
_PethMainPseConsumptionPower_Object = MibTableColumn
pethMainPseConsumptionPower = _PethMainPseConsumptionPower_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 3, 1, 1, 4),
    _PethMainPseConsumptionPower_Type()
)
pethMainPseConsumptionPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    pethMainPseConsumptionPower.setStatus("current")
if mibBuilder.loadTexts:
    pethMainPseConsumptionPower.setUnits("Watts")
if mibBuilder.loadTexts:
    pethMainPseConsumptionPower.setDescription("Measured usage power expressed in Watts.")


class _PethMainPseUsageThreshold_Type(Integer32):
    """Custom type pethMainPseUsageThreshold based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 99),
    )


_PethMainPseUsageThreshold_Type.__name__ = "Integer32"
_PethMainPseUsageThreshold_Object = MibTableColumn
pethMainPseUsageThreshold = _PethMainPseUsageThreshold_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 3, 1, 1, 5),
    _PethMainPseUsageThreshold_Type()
)
pethMainPseUsageThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pethMainPseUsageThreshold.setStatus("current")
if mibBuilder.loadTexts:
    pethMainPseUsageThreshold.setUnits("%")
if mibBuilder.loadTexts:
    pethMainPseUsageThreshold.setDescription("The usage threshold expressed in percents for comparing the measured power and initiating an alarm if the threshold is exceeded.")
_PethNotificationControl_ObjectIdentity = ObjectIdentity
pethNotificationControl = _PethNotificationControl_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 105, 1, 4)
)
_PethNotificationControlTable_Object = MibTable
pethNotificationControlTable = _PethNotificationControlTable_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 4, 1)
)
if mibBuilder.loadTexts:
    pethNotificationControlTable.setStatus("current")
if mibBuilder.loadTexts:
    pethNotificationControlTable.setDescription("A table of objects that display and control the Notification on a PSE device. Values of all read-write objects in this table are persistent at restart/reboot.")
_PethNotificationControlEntry_Object = MibTableRow
pethNotificationControlEntry = _PethNotificationControlEntry_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 4, 1, 1)
)
pethNotificationControlEntry.setIndexNames(
    (0, "POWER-ETHERNET-MIB", "pethNotificationControlGroupIndex"),
)
if mibBuilder.loadTexts:
    pethNotificationControlEntry.setStatus("current")
if mibBuilder.loadTexts:
    pethNotificationControlEntry.setDescription("A set of objects that control the Notification events.")


class _PethNotificationControlGroupIndex_Type(Integer32):
    """Custom type pethNotificationControlGroupIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_PethNotificationControlGroupIndex_Type.__name__ = "Integer32"
_PethNotificationControlGroupIndex_Object = MibTableColumn
pethNotificationControlGroupIndex = _PethNotificationControlGroupIndex_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 4, 1, 1, 1),
    _PethNotificationControlGroupIndex_Type()
)
pethNotificationControlGroupIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    pethNotificationControlGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    pethNotificationControlGroupIndex.setDescription("This variable uniquely identifies the group. Group means box in the stack, module in a rack and the value 1 MUST be used for non-modular devices. Furthermore, the same value MUST be used in this variable, pethPsePortGroupIndex, and pethMainPseGroupIndex to refer to a given box in a stack or module in a rack. ")
_PethNotificationControlEnable_Type = TruthValue
_PethNotificationControlEnable_Object = MibTableColumn
pethNotificationControlEnable = _PethNotificationControlEnable_Object(
    (1, 3, 6, 1, 2, 1, 105, 1, 4, 1, 1, 2),
    _PethNotificationControlEnable_Type()
)
pethNotificationControlEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    pethNotificationControlEnable.setStatus("current")
if mibBuilder.loadTexts:
    pethNotificationControlEnable.setDescription("This object controls, on a per-group basis, whether or not notifications from the agent are enabled. The value true(1) means that notifications are enabled; the value false(2) means that they are not.")
_PethConformance_ObjectIdentity = ObjectIdentity
pethConformance = _PethConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 105, 2)
)
_PethCompliances_ObjectIdentity = ObjectIdentity
pethCompliances = _PethCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 105, 2, 1)
)
_PethGroups_ObjectIdentity = ObjectIdentity
pethGroups = _PethGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 105, 2, 2)
)

# Managed Objects groups

pethPsePortGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 105, 2, 2, 1)
)
pethPsePortGroup.setObjects(
      *(("POWER-ETHERNET-MIB", "pethPsePortAdminEnable"),
        ("POWER-ETHERNET-MIB", "pethPsePortPowerPairsControlAbility"),
        ("POWER-ETHERNET-MIB", "pethPsePortPowerPairs"),
        ("POWER-ETHERNET-MIB", "pethPsePortDetectionStatus"),
        ("POWER-ETHERNET-MIB", "pethPsePortPowerPriority"),
        ("POWER-ETHERNET-MIB", "pethPsePortMPSAbsentCounter"),
        ("POWER-ETHERNET-MIB", "pethPsePortInvalidSignatureCounter"),
        ("POWER-ETHERNET-MIB", "pethPsePortPowerDeniedCounter"),
        ("POWER-ETHERNET-MIB", "pethPsePortOverLoadCounter"),
        ("POWER-ETHERNET-MIB", "pethPsePortShortCounter"),
        ("POWER-ETHERNET-MIB", "pethPsePortType"),
        ("POWER-ETHERNET-MIB", "pethPsePortPowerClassifications"))
)
if mibBuilder.loadTexts:
    pethPsePortGroup.setStatus("current")
if mibBuilder.loadTexts:
    pethPsePortGroup.setDescription("PSE Port objects.")

pethMainPseGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 105, 2, 2, 2)
)
pethMainPseGroup.setObjects(
      *(("POWER-ETHERNET-MIB", "pethMainPsePower"),
        ("POWER-ETHERNET-MIB", "pethMainPseOperStatus"),
        ("POWER-ETHERNET-MIB", "pethMainPseConsumptionPower"),
        ("POWER-ETHERNET-MIB", "pethMainPseUsageThreshold"))
)
if mibBuilder.loadTexts:
    pethMainPseGroup.setStatus("current")
if mibBuilder.loadTexts:
    pethMainPseGroup.setDescription("Main PSE Objects. ")

pethNotificationControlGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 105, 2, 2, 3)
)
pethNotificationControlGroup.setObjects(
    ("POWER-ETHERNET-MIB", "pethNotificationControlEnable")
)
if mibBuilder.loadTexts:
    pethNotificationControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    pethNotificationControlGroup.setDescription("Notification Control Objects. ")


# Notification objects

pethPsePortOnOffNotification = NotificationType(
    (1, 3, 6, 1, 2, 1, 105, 0, 1)
)
pethPsePortOnOffNotification.setObjects(
    ("POWER-ETHERNET-MIB", "pethPsePortDetectionStatus")
)
if mibBuilder.loadTexts:
    pethPsePortOnOffNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    pethPsePortOnOffNotification.setDescription(" This Notification indicates if Pse Port is delivering or not power to the PD. This Notification SHOULD be sent on every status change except in the searching mode. At least 500 msec must elapse between notifications being emitted by the same object instance.")

pethMainPowerUsageOnNotification = NotificationType(
    (1, 3, 6, 1, 2, 1, 105, 0, 2)
)
pethMainPowerUsageOnNotification.setObjects(
    ("POWER-ETHERNET-MIB", "pethMainPseConsumptionPower")
)
if mibBuilder.loadTexts:
    pethMainPowerUsageOnNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    pethMainPowerUsageOnNotification.setDescription(" This Notification indicate PSE Threshold usage indication is on, the usage power is above the threshold. At least 500 msec must elapse between notifications being emitted by the same object instance.")

pethMainPowerUsageOffNotification = NotificationType(
    (1, 3, 6, 1, 2, 1, 105, 0, 3)
)
pethMainPowerUsageOffNotification.setObjects(
    ("POWER-ETHERNET-MIB", "pethMainPseConsumptionPower")
)
if mibBuilder.loadTexts:
    pethMainPowerUsageOffNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    pethMainPowerUsageOffNotification.setDescription(" This Notification indicates PSE Threshold usage indication off, the usage power is below the threshold. At least 500 msec must elapse between notifications being emitted by the same object instance.")


# Notifications groups

pethPsePortNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 105, 2, 2, 4)
)
pethPsePortNotificationGroup.setObjects(
    ("POWER-ETHERNET-MIB", "pethPsePortOnOffNotification")
)
if mibBuilder.loadTexts:
    pethPsePortNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    pethPsePortNotificationGroup.setDescription("Pse Port Notifications.")

pethMainPowerNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 105, 2, 2, 5)
)
pethMainPowerNotificationGroup.setObjects(
      *(("POWER-ETHERNET-MIB", "pethMainPowerUsageOnNotification"),
        ("POWER-ETHERNET-MIB", "pethMainPowerUsageOffNotification"))
)
if mibBuilder.loadTexts:
    pethMainPowerNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    pethMainPowerNotificationGroup.setDescription("Main PSE Notifications.")


# Agent capabilities


# Module compliance

pethCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 105, 2, 1, 1)
)
pethCompliance.setObjects(
      *(("POWER-ETHERNET-MIB", "pethPsePortGroup"),
        ("POWER-ETHERNET-MIB", "pethPsePortNotificationGroup"),
        ("POWER-ETHERNET-MIB", "pethNotificationControlGroup"),
        ("POWER-ETHERNET-MIB", "pethMainPseGroup"),
        ("POWER-ETHERNET-MIB", "pethMainPowerNotificationGroup"))
)
if mibBuilder.loadTexts:
    pethCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    pethCompliance.setDescription("Describes the requirements for conformance to the Power Ethernet MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "POWER-ETHERNET-MIB",
    **{"powerEthernetMIB": powerEthernetMIB,
       "pethNotifications": pethNotifications,
       "pethPsePortOnOffNotification": pethPsePortOnOffNotification,
       "pethMainPowerUsageOnNotification": pethMainPowerUsageOnNotification,
       "pethMainPowerUsageOffNotification": pethMainPowerUsageOffNotification,
       "pethObjects": pethObjects,
       "pethPsePortTable": pethPsePortTable,
       "pethPsePortEntry": pethPsePortEntry,
       "pethPsePortGroupIndex": pethPsePortGroupIndex,
       "pethPsePortIndex": pethPsePortIndex,
       "pethPsePortAdminEnable": pethPsePortAdminEnable,
       "pethPsePortPowerPairsControlAbility": pethPsePortPowerPairsControlAbility,
       "pethPsePortPowerPairs": pethPsePortPowerPairs,
       "pethPsePortDetectionStatus": pethPsePortDetectionStatus,
       "pethPsePortPowerPriority": pethPsePortPowerPriority,
       "pethPsePortMPSAbsentCounter": pethPsePortMPSAbsentCounter,
       "pethPsePortType": pethPsePortType,
       "pethPsePortPowerClassifications": pethPsePortPowerClassifications,
       "pethPsePortInvalidSignatureCounter": pethPsePortInvalidSignatureCounter,
       "pethPsePortPowerDeniedCounter": pethPsePortPowerDeniedCounter,
       "pethPsePortOverLoadCounter": pethPsePortOverLoadCounter,
       "pethPsePortShortCounter": pethPsePortShortCounter,
       "pethMainPseObjects": pethMainPseObjects,
       "pethMainPseTable": pethMainPseTable,
       "pethMainPseEntry": pethMainPseEntry,
       "pethMainPseGroupIndex": pethMainPseGroupIndex,
       "pethMainPsePower": pethMainPsePower,
       "pethMainPseOperStatus": pethMainPseOperStatus,
       "pethMainPseConsumptionPower": pethMainPseConsumptionPower,
       "pethMainPseUsageThreshold": pethMainPseUsageThreshold,
       "pethNotificationControl": pethNotificationControl,
       "pethNotificationControlTable": pethNotificationControlTable,
       "pethNotificationControlEntry": pethNotificationControlEntry,
       "pethNotificationControlGroupIndex": pethNotificationControlGroupIndex,
       "pethNotificationControlEnable": pethNotificationControlEnable,
       "pethConformance": pethConformance,
       "pethCompliances": pethCompliances,
       "pethCompliance": pethCompliance,
       "pethGroups": pethGroups,
       "pethPsePortGroup": pethPsePortGroup,
       "pethMainPseGroup": pethMainPseGroup,
       "pethNotificationControlGroup": pethNotificationControlGroup,
       "pethPsePortNotificationGroup": pethPsePortNotificationGroup,
       "pethMainPowerNotificationGroup": pethMainPowerNotificationGroup}
)
