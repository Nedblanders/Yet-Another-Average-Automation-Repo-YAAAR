# SNMP MIB module (CISCO-TELEPRESENCE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-TELEPRESENCE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:09:20 2026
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

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoTelepresenceMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 643)
)
if mibBuilder.loadTexts:
    ciscoTelepresenceMIB.setRevisions(
        ("2014-07-18 00:00",
         "2012-07-17 00:00",
         "2012-03-23 00:00",
         "2011-08-23 00:00",
         "2010-07-23 00:00",
         "2010-07-13 00:00",
         "2009-07-12 00:00",
         "2008-02-13 00:00",
         "2007-12-11 00:00")
    )
if mibBuilder.loadTexts:
    ciscoTelepresenceMIB.setLastUpdated("201411240000Z")
if mibBuilder.loadTexts:
    ciscoTelepresenceMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoTelepresenceMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cochan@cisco.com")
if mibBuilder.loadTexts:
    ciscoTelepresenceMIB.setDescription("The MIB module defines the managed objects for a Telepresence system. Telepresence refers to a set of technologies which allow a person to feel as if they were present, to give the appearance that they were present, or to have an effect, at a location other than their true location. A complete Telepresence system includes one or more Telepresence CODECS and peripherals such as display, camera, speaker, microphone and presentation device. Peripherals are attached directly to a Telepresence CODEC via an interface. Some peripherals may have more than one interface to transmit audio and/or video data and provide a configuration and/or control access.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CtpSystemResetMode(TextualConvention, Integer32):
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
        *(("noRestart", 1),
          ("restartPending", 2),
          ("resetPending", 3),
          ("forceReset", 4))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention identifies the system reset mode. noRestart (1) -- No operation. restartPending (2) -- Restart a system without shutting down when there is no active call; otherwise, system will be restarted after the call is terminated. resetPending (3) -- Shut down a system and bring it back up if there is no active call; otherwise, system will be reset after the call is terminated. forceReset (4) -- Shut down a system and bring it back up no matter if there is an active call or not."


class CtpPeripheralCableCode(TextualConvention, Integer32):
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
        *(("plugged", 1),
          ("loose", 2),
          ("unplugged", 3),
          ("unknown", 4),
          ("internalError", 5))
    )

    if mibBuilder.loadTexts:
        description = "The textual convention identifies cable status of the attached peripheral through HDMI. plugged (1) -- Peripheral cable is plugged. loose (2) -- Peripheral cable is loose. unplugged (3) -- Peripheral cable is unplugged. unknown (4) -- Cannot detect peripheral cable status. internalError (5) -- Internal error."


class CtpPeripheralPowerCode(TextualConvention, Integer32):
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
        *(("on", 1),
          ("standby", 2),
          ("off", 3),
          ("unknown", 4),
          ("internalError", 5))
    )

    if mibBuilder.loadTexts:
        description = "The textual convention identifies power status of the attached peripheral through HDMI. on (1) -- Peripheral power is on. standby (2) -- Peripheral power is in standby mode. off (3) -- Peripheral power is off. unknown (4) -- Cannot detect peripheral power status. internalError (5) -- Internal error."


class CtpPeripheralStatusCode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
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
        *(("noError", 0),
          ("other", 1),
          ("cableError", 2),
          ("powerError", 3),
          ("mgmtSysConfigError", 4),
          ("systemError", 5),
          ("deviceError", 6),
          ("linkError", 7),
          ("commError", 8),
          ("detectionDisabled", 9))
    )

    if mibBuilder.loadTexts:
        description = "The textual convention identifies the peripheral status. noError (0) -- Expected peripheral device is functioning through the attached port. other (1) -- None of the listed state. cableError (2) -- Expected peripheral device has cabling issue. powerError (3) -- Expected peripheral device has power issue. mgmtSysConfigError (4) -- Expected peripheral device has communications management system configuration issue. systemError (5) -- Telepresence system error. deviceError (6) -- Expected peripheral device is attached but not fully functional. linkError (7) -- Expected peripheral device has port level link issue. commError (8) -- Expected peripheral device has port level communication issue. detectionDisabled (9) -- Status detection has been disabled."


class CtpSystemAccessProtocol(TextualConvention, Integer32):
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
        *(("http", 1),
          ("snmp", 2),
          ("ssh", 3))
    )

    if mibBuilder.loadTexts:
        description = "The textual convention identifies supported Telepresence user access protocol. http (1) -- Hypertext Transfer Protocol (HTTP) snmp (2) -- Simple Network Management Protocol (SNMP) ssh (3) -- Secure Shell (SSH)"


class CtpPeripheralDeviceCategoryCode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("other", 1),
          ("uplinkDevice", 2),
          ("ipPhone", 3),
          ("camera", 4),
          ("display", 5),
          ("secCodec", 6),
          ("docCamera", 7),
          ("projector", 8),
          ("dviDevice", 9),
          ("presentationCodec", 10),
          ("auxiliaryControlUnit", 11),
          ("audioExpansionUnit", 12),
          ("microphone", 13),
          ("headset", 14),
          ("positionMic", 15),
          ("digitialMediaSystem", 16),
          ("auxHDMIOutputDevice", 17),
          ("uiDevice", 18),
          ("auxHDMIInputDevice", 19),
          ("bringYourOwnDevice", 20))
    )

    if mibBuilder.loadTexts:
        description = "The textual convention identifies the peripheral type. unknown (0) -- Unknown Device other (1) -- None of the listed device uplinkDevice (2) -- Device attached to CTS uplink port ipPhone (3) -- IP phone camera (4) -- Camera display (5) -- Display secCodec (6) -- CTS secondary codec docCamera (7) -- Document camera projector (8) -- Projector dviDevice (9) -- Device attached to DVI port presentationCodec (10) -- CTS codec process presentation -- stream auxiliaryControlUnit (11) -- Auxiliary control unit audioExpansionUnit (12) -- Audio expansion unit microphone (13) -- Microphone headset (14) -- Headset positionMic (15) -- Position microphone digitalMediaSystem (16) -- Digitial Media System auxHDMIOuputDevice (17) -- Auxiliary HDMI output device uiDevice (18) -- User Interface device for CTS auxHDMIInputDevice (19) -- HDMI input enabled device bringYourOwnDevice (20) -- Bring Your Own Device, -- like PC,Laptop,Tablet etc"


# MIB Managed Objects in the order of their OIDs

_CiscoTelepresenceMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoTelepresenceMIBNotifs = _CiscoTelepresenceMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 0)
)
_CiscoTelepresenceMIBObjects_ObjectIdentity = ObjectIdentity
ciscoTelepresenceMIBObjects = _CiscoTelepresenceMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1)
)
_CtpObjects_ObjectIdentity = ObjectIdentity
ctpObjects = _CtpObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 1)
)


class _CtpPeripheralErrorNotifyEnable_Type(TruthValue):
    """Custom type ctpPeripheralErrorNotifyEnable based on TruthValue"""
    defaultValue = 2


_CtpPeripheralErrorNotifyEnable_Type.__name__ = "TruthValue"
_CtpPeripheralErrorNotifyEnable_Object = MibScalar
ctpPeripheralErrorNotifyEnable = _CtpPeripheralErrorNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 1, 1),
    _CtpPeripheralErrorNotifyEnable_Type()
)
ctpPeripheralErrorNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctpPeripheralErrorNotifyEnable.setStatus("deprecated")
if mibBuilder.loadTexts:
    ctpPeripheralErrorNotifyEnable.setDescription("This object controls generation of ctpPeripheralErrorNotification. When the object is 'true(1)', generation of ctpPeripheralErrorNotification is enabled. When the object is 'false(2)', generation of ctpPeripheralErrorNotification is disabled. ctpPeripheralErrorNotifyEnable object is superseded by ctpPeriStatusChangeNotifyEnable.")


class _CtpSysUserAuthFailNotifyEnable_Type(TruthValue):
    """Custom type ctpSysUserAuthFailNotifyEnable based on TruthValue"""
    defaultValue = 2


_CtpSysUserAuthFailNotifyEnable_Type.__name__ = "TruthValue"
_CtpSysUserAuthFailNotifyEnable_Object = MibScalar
ctpSysUserAuthFailNotifyEnable = _CtpSysUserAuthFailNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 1, 2),
    _CtpSysUserAuthFailNotifyEnable_Type()
)
ctpSysUserAuthFailNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailNotifyEnable.setDescription("This object controls generation of ctpSysUserAuthFailNotification. When the object is 'true(1)', generation of ctpSysUserAuthFailNotification is enabled. When the object is 'false(2)', generation of ctpSysUserAuthFailNotification is disabled.")


class _CtpSystemReset_Type(CtpSystemResetMode):
    """Custom type ctpSystemReset based on CtpSystemResetMode"""
    defaultValue = 1


_CtpSystemReset_Type.__name__ = "CtpSystemResetMode"
_CtpSystemReset_Object = MibScalar
ctpSystemReset = _CtpSystemReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 1, 3),
    _CtpSystemReset_Type()
)
ctpSystemReset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctpSystemReset.setStatus("current")
if mibBuilder.loadTexts:
    ctpSystemReset.setDescription("This object is used to reset or restart a Telepresence system.")


class _CtpPeriStatusChangeNotifyEnable_Type(TruthValue):
    """Custom type ctpPeriStatusChangeNotifyEnable based on TruthValue"""
    defaultValue = 2


_CtpPeriStatusChangeNotifyEnable_Type.__name__ = "TruthValue"
_CtpPeriStatusChangeNotifyEnable_Object = MibScalar
ctpPeriStatusChangeNotifyEnable = _CtpPeriStatusChangeNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 1, 4),
    _CtpPeriStatusChangeNotifyEnable_Type()
)
ctpPeriStatusChangeNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctpPeriStatusChangeNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeriStatusChangeNotifyEnable.setDescription("This object controls generation of ctpPeriStatusChangeNotification. When the object is 'true(1)', generation of ctpPeriStatusChangeNotification is enabled. When the object is 'false(2)', generation of ctpPeriStatusChangeNotification is disabled.")
_CtpVlanId_Type = Unsigned32
_CtpVlanId_Object = MibScalar
ctpVlanId = _CtpVlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 1, 5),
    _CtpVlanId_Type()
)
ctpVlanId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctpVlanId.setStatus("current")
if mibBuilder.loadTexts:
    ctpVlanId.setDescription("This object specifies the Telepresence system VLAN ID.")
_CtpDefaultGatewayAddrType_Type = InetAddressType
_CtpDefaultGatewayAddrType_Object = MibScalar
ctpDefaultGatewayAddrType = _CtpDefaultGatewayAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 1, 6),
    _CtpDefaultGatewayAddrType_Type()
)
ctpDefaultGatewayAddrType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctpDefaultGatewayAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctpDefaultGatewayAddrType.setDescription("This object specifies the type of address contained in the corresponding instance of ctpDefaultGateway.")
_CtpDefaultGateway_Type = InetAddress
_CtpDefaultGateway_Object = MibScalar
ctpDefaultGateway = _CtpDefaultGateway_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 1, 7),
    _CtpDefaultGateway_Type()
)
ctpDefaultGateway.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctpDefaultGateway.setStatus("current")
if mibBuilder.loadTexts:
    ctpDefaultGateway.setDescription("This object specifies the Telepresence system default gateway.")
_CtpPeripheralStatusObjects_ObjectIdentity = ObjectIdentity
ctpPeripheralStatusObjects = _CtpPeripheralStatusObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2)
)
_CtpPeripheralStatusTable_Object = MibTable
ctpPeripheralStatusTable = _CtpPeripheralStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ctpPeripheralStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralStatusTable.setDescription("The table contains system peripheral information. An entry in this table has a corresponding entry, INDEX-ed by the same value of ctpPeripheralIndex, in the table relevant to the type of interface: ctpEtherPeripheralStatusTable for Ethernet, ctpHDMIPeripheralStatusTable for HDMI or ctpDVIPeripheralStatusTable for DVI.")
_CtpPeripheralStatusEntry_Object = MibTableRow
ctpPeripheralStatusEntry = _CtpPeripheralStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 1, 1)
)
ctpPeripheralStatusEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-MIB", "ctpPeripheralIndex"),
)
if mibBuilder.loadTexts:
    ctpPeripheralStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralStatusEntry.setDescription("An entry contains information about one peripheral which is configured or detected by a Telepresence system.")
_CtpPeripheralIndex_Type = Unsigned32
_CtpPeripheralIndex_Object = MibTableColumn
ctpPeripheralIndex = _CtpPeripheralIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 1, 1, 1),
    _CtpPeripheralIndex_Type()
)
ctpPeripheralIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctpPeripheralIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralIndex.setDescription("This object specifies a unique index for a peripheral which is attached to a Telepresence system.")


class _CtpPeripheralDescription_Type(SnmpAdminString):
    """Custom type ctpPeripheralDescription based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CtpPeripheralDescription_Type.__name__ = "SnmpAdminString"
_CtpPeripheralDescription_Object = MibTableColumn
ctpPeripheralDescription = _CtpPeripheralDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 1, 1, 2),
    _CtpPeripheralDescription_Type()
)
ctpPeripheralDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpPeripheralDescription.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralDescription.setDescription("This object specifies a description of the attached peripheral. Peripheral description may be the peripheral type, model and/or version information or a peripheral signal description.")
_CtpPeripheralStatus_Type = CtpPeripheralStatusCode
_CtpPeripheralStatus_Object = MibTableColumn
ctpPeripheralStatus = _CtpPeripheralStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 1, 1, 3),
    _CtpPeripheralStatus_Type()
)
ctpPeripheralStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpPeripheralStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralStatus.setDescription("This object specifies a peripheral status.")
_CtpPeripheralDeviceCategory_Type = CtpPeripheralDeviceCategoryCode
_CtpPeripheralDeviceCategory_Object = MibTableColumn
ctpPeripheralDeviceCategory = _CtpPeripheralDeviceCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 1, 1, 4),
    _CtpPeripheralDeviceCategory_Type()
)
ctpPeripheralDeviceCategory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpPeripheralDeviceCategory.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralDeviceCategory.setDescription("This object specifies a peripheral category of a device.")
_CtpPeripheralDeviceNumber_Type = Unsigned32
_CtpPeripheralDeviceNumber_Object = MibTableColumn
ctpPeripheralDeviceNumber = _CtpPeripheralDeviceNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 1, 1, 5),
    _CtpPeripheralDeviceNumber_Type()
)
ctpPeripheralDeviceNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpPeripheralDeviceNumber.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralDeviceNumber.setDescription("This object specifies a device number for a peripheral. Device number is unique within the same peripheral device category.")
_CtpEtherPeripheralStatusTable_Object = MibTable
ctpEtherPeripheralStatusTable = _CtpEtherPeripheralStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 2)
)
if mibBuilder.loadTexts:
    ctpEtherPeripheralStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    ctpEtherPeripheralStatusTable.setDescription("The table contains information about all peripherals connected to the system via Ethernet port.")
_CtpEtherPeripheralStatusEntry_Object = MibTableRow
ctpEtherPeripheralStatusEntry = _CtpEtherPeripheralStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 2, 1)
)
ctpEtherPeripheralStatusEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-MIB", "ctpPeripheralIndex"),
    (0, "CISCO-TELEPRESENCE-MIB", "ctpEtherPeripheralIndex"),
)
if mibBuilder.loadTexts:
    ctpEtherPeripheralStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctpEtherPeripheralStatusEntry.setDescription("An entry contains information about one peripheral attached to the Telepresence system via Ethernet.")
_CtpEtherPeripheralIndex_Type = Unsigned32
_CtpEtherPeripheralIndex_Object = MibTableColumn
ctpEtherPeripheralIndex = _CtpEtherPeripheralIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 2, 1, 1),
    _CtpEtherPeripheralIndex_Type()
)
ctpEtherPeripheralIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctpEtherPeripheralIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpEtherPeripheralIndex.setDescription("This object specifies a unique number for a peripheral Ethernet interface. If no peripheral has more than one Ethernet interface, this object will have value '1'.")
_CtpEtherPeripheralIfIndex_Type = InterfaceIndexOrZero
_CtpEtherPeripheralIfIndex_Object = MibTableColumn
ctpEtherPeripheralIfIndex = _CtpEtherPeripheralIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 2, 1, 2),
    _CtpEtherPeripheralIfIndex_Type()
)
ctpEtherPeripheralIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpEtherPeripheralIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpEtherPeripheralIfIndex.setDescription("The object specifies an index value that uniquely identifies the interface to which this entry is applicable. The interface identified by a particular value of this index is the same interface as identified by the same value of the IF-MIB's ifIndex. If this entry doesn't have corresponding ifIndex, then this value will have value '0'.")
_CtpEtherPeripheralAddrType_Type = InetAddressType
_CtpEtherPeripheralAddrType_Object = MibTableColumn
ctpEtherPeripheralAddrType = _CtpEtherPeripheralAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 2, 1, 3),
    _CtpEtherPeripheralAddrType_Type()
)
ctpEtherPeripheralAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpEtherPeripheralAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctpEtherPeripheralAddrType.setDescription("This object specifies the type of address contained in the corresponding instance of ctpEtherPeripheralAddr.")
_CtpEtherPeripheralAddr_Type = InetAddress
_CtpEtherPeripheralAddr_Object = MibTableColumn
ctpEtherPeripheralAddr = _CtpEtherPeripheralAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 2, 1, 4),
    _CtpEtherPeripheralAddr_Type()
)
ctpEtherPeripheralAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpEtherPeripheralAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctpEtherPeripheralAddr.setDescription("This object specifies the address of the attached peripheral in the format given by the corresponding instance of ctpEtherPeripheralAddrType.")
_CtpEtherPeripheralStatus_Type = CtpPeripheralStatusCode
_CtpEtherPeripheralStatus_Object = MibTableColumn
ctpEtherPeripheralStatus = _CtpEtherPeripheralStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 2, 1, 5),
    _CtpEtherPeripheralStatus_Type()
)
ctpEtherPeripheralStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpEtherPeripheralStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctpEtherPeripheralStatus.setDescription("This object specifies attached peripheral status retrieved via Ethernet port.")
_CtpHDMIPeripheralStatusTable_Object = MibTable
ctpHDMIPeripheralStatusTable = _CtpHDMIPeripheralStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 3)
)
if mibBuilder.loadTexts:
    ctpHDMIPeripheralStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    ctpHDMIPeripheralStatusTable.setDescription("The table contains information about all peripherals connected to the system via HDMI.")
_CtpHDMIPeripheralStatusEntry_Object = MibTableRow
ctpHDMIPeripheralStatusEntry = _CtpHDMIPeripheralStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 3, 1)
)
ctpHDMIPeripheralStatusEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-MIB", "ctpPeripheralIndex"),
    (0, "CISCO-TELEPRESENCE-MIB", "ctpHDMIPeripheralIndex"),
)
if mibBuilder.loadTexts:
    ctpHDMIPeripheralStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctpHDMIPeripheralStatusEntry.setDescription("An entry contains information about one Telepresence HDMI peripheral.")
_CtpHDMIPeripheralIndex_Type = Unsigned32
_CtpHDMIPeripheralIndex_Object = MibTableColumn
ctpHDMIPeripheralIndex = _CtpHDMIPeripheralIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 3, 1, 1),
    _CtpHDMIPeripheralIndex_Type()
)
ctpHDMIPeripheralIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctpHDMIPeripheralIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpHDMIPeripheralIndex.setDescription("This object specifies a unique number for a peripheral HDMI. If no peripheral has more than one HDMI, this object will have value '1'.")
_CtpHDMIPeripheralCableStatus_Type = CtpPeripheralCableCode
_CtpHDMIPeripheralCableStatus_Object = MibTableColumn
ctpHDMIPeripheralCableStatus = _CtpHDMIPeripheralCableStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 3, 1, 2),
    _CtpHDMIPeripheralCableStatus_Type()
)
ctpHDMIPeripheralCableStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpHDMIPeripheralCableStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctpHDMIPeripheralCableStatus.setDescription("This object specifies cable status of an attached peripheral. This object is set to 'loose' if system detects cable is 'unplugged' but power is 'on'.")
_CtpHDMIPeripheralPowerStatus_Type = CtpPeripheralPowerCode
_CtpHDMIPeripheralPowerStatus_Object = MibTableColumn
ctpHDMIPeripheralPowerStatus = _CtpHDMIPeripheralPowerStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 3, 1, 3),
    _CtpHDMIPeripheralPowerStatus_Type()
)
ctpHDMIPeripheralPowerStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpHDMIPeripheralPowerStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctpHDMIPeripheralPowerStatus.setDescription("This object specifies power status of an attached peripheral. This object is set to 'unknown' if system detects cable is 'unplugged'.")
_CtpDVIPeripheralStatusTable_Object = MibTable
ctpDVIPeripheralStatusTable = _CtpDVIPeripheralStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 4)
)
if mibBuilder.loadTexts:
    ctpDVIPeripheralStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    ctpDVIPeripheralStatusTable.setDescription("The table contains information about all peripherals connected to the system via DVI.")
_CtpDVIPeripheralStatusEntry_Object = MibTableRow
ctpDVIPeripheralStatusEntry = _CtpDVIPeripheralStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 4, 1)
)
ctpDVIPeripheralStatusEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-MIB", "ctpPeripheralIndex"),
    (0, "CISCO-TELEPRESENCE-MIB", "ctpDVIPeripheralIndex"),
)
if mibBuilder.loadTexts:
    ctpDVIPeripheralStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctpDVIPeripheralStatusEntry.setDescription("An entry contains information about one peripheral attached to the Telepresence system via DVI.")
_CtpDVIPeripheralIndex_Type = Unsigned32
_CtpDVIPeripheralIndex_Object = MibTableColumn
ctpDVIPeripheralIndex = _CtpDVIPeripheralIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 4, 1, 1),
    _CtpDVIPeripheralIndex_Type()
)
ctpDVIPeripheralIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctpDVIPeripheralIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpDVIPeripheralIndex.setDescription("This object specifies a unique number for a peripheral DVI. If no peripheral has more than one DVI, this object will have value '1'. Note that some Telepresence systems have no DVI port and some Telepresence systems have only one DVI port.")
_CtpDVIPeripheralCableStatus_Type = CtpPeripheralCableCode
_CtpDVIPeripheralCableStatus_Object = MibTableColumn
ctpDVIPeripheralCableStatus = _CtpDVIPeripheralCableStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 4, 1, 2),
    _CtpDVIPeripheralCableStatus_Type()
)
ctpDVIPeripheralCableStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpDVIPeripheralCableStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctpDVIPeripheralCableStatus.setDescription("This object specifies attached device cable status reported by DVI.")
_CtpRS232PeripheralStatusTable_Object = MibTable
ctpRS232PeripheralStatusTable = _CtpRS232PeripheralStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 5)
)
if mibBuilder.loadTexts:
    ctpRS232PeripheralStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    ctpRS232PeripheralStatusTable.setDescription("The table contains information about all peripherals connected to the system via RS-232.")
_CtpRS232PeripheralStatusEntry_Object = MibTableRow
ctpRS232PeripheralStatusEntry = _CtpRS232PeripheralStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 5, 1)
)
ctpRS232PeripheralStatusEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-MIB", "ctpPeripheralIndex"),
    (0, "CISCO-TELEPRESENCE-MIB", "ctpRS232PeripheralIndex"),
)
if mibBuilder.loadTexts:
    ctpRS232PeripheralStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctpRS232PeripheralStatusEntry.setDescription("An entry contains information about one peripheral attached to the Telepresence system via RS-232.")
_CtpRS232PeripheralIndex_Type = Unsigned32
_CtpRS232PeripheralIndex_Object = MibTableColumn
ctpRS232PeripheralIndex = _CtpRS232PeripheralIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 5, 1, 1),
    _CtpRS232PeripheralIndex_Type()
)
ctpRS232PeripheralIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctpRS232PeripheralIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpRS232PeripheralIndex.setDescription("This object specifies a unique number for a peripheral RS-232. If no peripheral has more than one RS-232, this object will have value '1'. Note that some Telepresence systems have no RS-232 port.")
_CtpRS232PortIndex_Type = InterfaceIndexOrZero
_CtpRS232PortIndex_Object = MibTableColumn
ctpRS232PortIndex = _CtpRS232PortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 5, 1, 2),
    _CtpRS232PortIndex_Type()
)
ctpRS232PortIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpRS232PortIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpRS232PortIndex.setDescription("The object specifies an index value that uniquely identifies the RS-232 port to which this entry is applicable. Its value is the same as RS-232-MIB's rs232PortIndex for the port. If RS-232-MIB is not supported by the agent, then this value will have value '0'.")


class _CtpRS232PeripheralConnStatus_Type(Integer32):
    """Custom type ctpRS232PeripheralConnStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("connected", 1),
          ("unknown", 2))
    )


_CtpRS232PeripheralConnStatus_Type.__name__ = "Integer32"
_CtpRS232PeripheralConnStatus_Object = MibTableColumn
ctpRS232PeripheralConnStatus = _CtpRS232PeripheralConnStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 5, 1, 3),
    _CtpRS232PeripheralConnStatus_Type()
)
ctpRS232PeripheralConnStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpRS232PeripheralConnStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctpRS232PeripheralConnStatus.setDescription("This object specifies peripheral which is connected via RS232. When the object is 'connected(1)', peripheral connection via RS232 is working properly. When the object is 'unknown(2)', peripheral connection via RS232 is not working properly. It may due to device problem or connection problem.")
_CtpPeripheralAttributeTable_Object = MibTable
ctpPeripheralAttributeTable = _CtpPeripheralAttributeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 6)
)
if mibBuilder.loadTexts:
    ctpPeripheralAttributeTable.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralAttributeTable.setDescription("The table contains information about attributes for the peripherals which are connected to the system. Peripheral attribute may specify peripheral's component information, for example, an entry may specify lifetime of a lamp on a presentation device.")
_CtpPeripheralAttributeEntry_Object = MibTableRow
ctpPeripheralAttributeEntry = _CtpPeripheralAttributeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 6, 1)
)
ctpPeripheralAttributeEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-MIB", "ctpPeripheralIndex"),
    (0, "CISCO-TELEPRESENCE-MIB", "ctpPeripheralAttributeIndex"),
)
if mibBuilder.loadTexts:
    ctpPeripheralAttributeEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralAttributeEntry.setDescription("An entry contains information about one peripheral attribute related to the peripheral specified by ctpPeripheralIndex.")
_CtpPeripheralAttributeIndex_Type = Unsigned32
_CtpPeripheralAttributeIndex_Object = MibTableColumn
ctpPeripheralAttributeIndex = _CtpPeripheralAttributeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 6, 1, 1),
    _CtpPeripheralAttributeIndex_Type()
)
ctpPeripheralAttributeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctpPeripheralAttributeIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralAttributeIndex.setDescription("This object specifies a unique number for a peripheral attribute. If no peripheral has more than one attribute, this object will have value '1'.")


class _CtpPeripheralAttributeDescr_Type(Integer32):
    """Custom type ctpPeripheralAttributeDescr based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("lampOperTime", 1),
          ("lampState", 2),
          ("powerSwitchState", 3))
    )


_CtpPeripheralAttributeDescr_Type.__name__ = "Integer32"
_CtpPeripheralAttributeDescr_Object = MibTableColumn
ctpPeripheralAttributeDescr = _CtpPeripheralAttributeDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 6, 1, 2),
    _CtpPeripheralAttributeDescr_Type()
)
ctpPeripheralAttributeDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpPeripheralAttributeDescr.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralAttributeDescr.setDescription("This object specifies description of a attribute. The supported attributes are lampOperTime(1) -- indicate the lamp operating time of a peripheral lampState(2) -- indicate the lamp state powerSwitchState(3) -- indicate the power on/off state of a peripheral Note that not all peripheral contains all the supported attributes. Agent reports whatever is available.")
_CtpPeripheralAttributeValue_Type = Unsigned32
_CtpPeripheralAttributeValue_Object = MibTableColumn
ctpPeripheralAttributeValue = _CtpPeripheralAttributeValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 6, 1, 3),
    _CtpPeripheralAttributeValue_Type()
)
ctpPeripheralAttributeValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpPeripheralAttributeValue.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralAttributeValue.setDescription("This object specifies value of the attribute corresponding to ctpPeripheralAttributeDescr. The possible value of the supported attributes is listed as the following: Attribute Unit SYNTAX ----------------------------------------------------------- lampOperTime hours Unsigned32(0..4294967295) lampState INTEGER { on(1), off(2), failure(3), unknown(4) } powerSwitchState INTEGER { on(1), off(2), unknown(3) }")
_CtpUSBPeripheralStatusTable_Object = MibTable
ctpUSBPeripheralStatusTable = _CtpUSBPeripheralStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 7)
)
if mibBuilder.loadTexts:
    ctpUSBPeripheralStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    ctpUSBPeripheralStatusTable.setDescription("This table contains information about all the peripherals connected to the system via USB.")
_CtpUSBPeripheralStatusEntry_Object = MibTableRow
ctpUSBPeripheralStatusEntry = _CtpUSBPeripheralStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 7, 1)
)
ctpUSBPeripheralStatusEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-MIB", "ctpPeripheralIndex"),
    (0, "CISCO-TELEPRESENCE-MIB", "ctpUSBPeripheralIndex"),
)
if mibBuilder.loadTexts:
    ctpUSBPeripheralStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctpUSBPeripheralStatusEntry.setDescription("An entry drescribes a peripheral connected to the Telepresence system through USB.")
_CtpUSBPeripheralIndex_Type = Unsigned32
_CtpUSBPeripheralIndex_Object = MibTableColumn
ctpUSBPeripheralIndex = _CtpUSBPeripheralIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 7, 1, 1),
    _CtpUSBPeripheralIndex_Type()
)
ctpUSBPeripheralIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctpUSBPeripheralIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpUSBPeripheralIndex.setDescription("This object indicates an arbitrary positive, integer-value that uniquely identifies the USB peripheral.")
_CtpUSBPeripheralCableStatus_Type = CtpPeripheralCableCode
_CtpUSBPeripheralCableStatus_Object = MibTableColumn
ctpUSBPeripheralCableStatus = _CtpUSBPeripheralCableStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 7, 1, 2),
    _CtpUSBPeripheralCableStatus_Type()
)
ctpUSBPeripheralCableStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpUSBPeripheralCableStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctpUSBPeripheralCableStatus.setDescription("This object indicates the status of the cable attaching the USB peripheral.")


class _CtpUSBPeripheralPowerStatus_Type(Integer32):
    """Custom type ctpUSBPeripheralPowerStatus based on Integer32"""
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
        *(("unknown", 1),
          ("self", 2),
          ("bus", 3),
          ("both", 4))
    )


_CtpUSBPeripheralPowerStatus_Type.__name__ = "Integer32"
_CtpUSBPeripheralPowerStatus_Object = MibTableColumn
ctpUSBPeripheralPowerStatus = _CtpUSBPeripheralPowerStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 7, 1, 3),
    _CtpUSBPeripheralPowerStatus_Type()
)
ctpUSBPeripheralPowerStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpUSBPeripheralPowerStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctpUSBPeripheralPowerStatus.setDescription("This object indicates the source of power for the attached USB peripheral: 'unknown' - The source of power is unknown. 'self' - The USB peripheral is externally powered. 'bus' - The USB peripheral is powered by the USB bus. 'both' - The USB peripheral can be powered by both the USB bus or self")


class _CtpUSBPeripheralPortType_Type(Integer32):
    """Custom type ctpUSBPeripheralPortType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("host", 1),
          ("device", 2),
          ("hub", 3))
    )


_CtpUSBPeripheralPortType_Type.__name__ = "Integer32"
_CtpUSBPeripheralPortType_Object = MibTableColumn
ctpUSBPeripheralPortType = _CtpUSBPeripheralPortType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 7, 1, 4),
    _CtpUSBPeripheralPortType_Type()
)
ctpUSBPeripheralPortType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpUSBPeripheralPortType.setStatus("current")
if mibBuilder.loadTexts:
    ctpUSBPeripheralPortType.setDescription("This object indicates the type of device connected to the USB port: 'host' - no device os connected to the port 'device' - a usb device is connected to the port 'hub' - a usb hub is connected to the port")


class _CtpUSBPeripheralPortRate_Type(Integer32):
    """Custom type ctpUSBPeripheralPortRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("low", 1),
          ("full", 2),
          ("high", 3))
    )


_CtpUSBPeripheralPortRate_Type.__name__ = "Integer32"
_CtpUSBPeripheralPortRate_Object = MibTableColumn
ctpUSBPeripheralPortRate = _CtpUSBPeripheralPortRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 7, 1, 5),
    _CtpUSBPeripheralPortRate_Type()
)
ctpUSBPeripheralPortRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpUSBPeripheralPortRate.setStatus("current")
if mibBuilder.loadTexts:
    ctpUSBPeripheralPortRate.setDescription("This object indicates the current operational rate of the USB peripheral: 'unknown' - The USB port rate is unknown 'low' - The USB port rate is at 1.5 Mbps. 'full' - The USB port rate is at 12 Mbps. 'high' - The USB port rate is at 480 Mbps.")
_Ctp802dot11PeripheralStatusTable_Object = MibTable
ctp802dot11PeripheralStatusTable = _Ctp802dot11PeripheralStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 8)
)
if mibBuilder.loadTexts:
    ctp802dot11PeripheralStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    ctp802dot11PeripheralStatusTable.setDescription("The table contains information about all peripherals connected to the system via 802dot11.")
_Ctp802dot11PeripheralStatusEntry_Object = MibTableRow
ctp802dot11PeripheralStatusEntry = _Ctp802dot11PeripheralStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 8, 1)
)
ctp802dot11PeripheralStatusEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-MIB", "ctpPeripheralIndex"),
    (0, "CISCO-TELEPRESENCE-MIB", "ctp802dot11PeripheralIndex"),
)
if mibBuilder.loadTexts:
    ctp802dot11PeripheralStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctp802dot11PeripheralStatusEntry.setDescription("An entry describes one Telepresence 802dot11 peripheral.")
_Ctp802dot11PeripheralIndex_Type = Unsigned32
_Ctp802dot11PeripheralIndex_Object = MibTableColumn
ctp802dot11PeripheralIndex = _Ctp802dot11PeripheralIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 8, 1, 1),
    _Ctp802dot11PeripheralIndex_Type()
)
ctp802dot11PeripheralIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctp802dot11PeripheralIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctp802dot11PeripheralIndex.setDescription("This object indicates an arbitrary positive, integer-value that uniquely identifies the IEEE 802.11 peripheral.")
_Ctp802dot11PeripheralIfIndex_Type = InterfaceIndexOrZero
_Ctp802dot11PeripheralIfIndex_Object = MibTableColumn
ctp802dot11PeripheralIfIndex = _Ctp802dot11PeripheralIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 8, 1, 2),
    _Ctp802dot11PeripheralIfIndex_Type()
)
ctp802dot11PeripheralIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctp802dot11PeripheralIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctp802dot11PeripheralIfIndex.setDescription("This object indicates an index value that uniquely identifies the interface to which this entry is applicable. If this entry doesn't have corresponding ifIndex, then this value will have value '0'.")
_Ctp802dot11PeripheralAddrType_Type = InetAddressType
_Ctp802dot11PeripheralAddrType_Object = MibTableColumn
ctp802dot11PeripheralAddrType = _Ctp802dot11PeripheralAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 8, 1, 3),
    _Ctp802dot11PeripheralAddrType_Type()
)
ctp802dot11PeripheralAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctp802dot11PeripheralAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctp802dot11PeripheralAddrType.setDescription("This object indicates the type of address indicated by the corresponding instance of ctp802dot11PeripheralAddr.")
_Ctp802dot11PeripheralAddr_Type = InetAddress
_Ctp802dot11PeripheralAddr_Object = MibTableColumn
ctp802dot11PeripheralAddr = _Ctp802dot11PeripheralAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 8, 1, 4),
    _Ctp802dot11PeripheralAddr_Type()
)
ctp802dot11PeripheralAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctp802dot11PeripheralAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctp802dot11PeripheralAddr.setDescription("This object indicates the address of the attached peripheral in the format indicated by the corresponding instance of ctp802dot11PeripheralAddrType.")
_Ctp802dot11PeripheralLinkStrength_Type = Unsigned32
_Ctp802dot11PeripheralLinkStrength_Object = MibTableColumn
ctp802dot11PeripheralLinkStrength = _Ctp802dot11PeripheralLinkStrength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 8, 1, 5),
    _Ctp802dot11PeripheralLinkStrength_Type()
)
ctp802dot11PeripheralLinkStrength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctp802dot11PeripheralLinkStrength.setStatus("current")
if mibBuilder.loadTexts:
    ctp802dot11PeripheralLinkStrength.setDescription("This object indicates the link strength of an IEEE 802.11 link for a peripheral. A return value of 0 indicates the link is not connected. A return value between 1 - 5 indicates the strength of the link, with 1 being the weakest and 5 being the strongest.")
_Ctp802dot11PeripheralLinkStatus_Type = CtpPeripheralCableCode
_Ctp802dot11PeripheralLinkStatus_Object = MibTableColumn
ctp802dot11PeripheralLinkStatus = _Ctp802dot11PeripheralLinkStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 8, 1, 6),
    _Ctp802dot11PeripheralLinkStatus_Type()
)
ctp802dot11PeripheralLinkStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctp802dot11PeripheralLinkStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctp802dot11PeripheralLinkStatus.setDescription("This object indicates the link status of the attached peripheral via IEEE 802.11 link.")
_CtpDPPeripheralStatusTable_Object = MibTable
ctpDPPeripheralStatusTable = _CtpDPPeripheralStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 9)
)
if mibBuilder.loadTexts:
    ctpDPPeripheralStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    ctpDPPeripheralStatusTable.setDescription("The table contains information about all peripherals connected to the system via DP.")
_CtpDPPeripheralStatusEntry_Object = MibTableRow
ctpDPPeripheralStatusEntry = _CtpDPPeripheralStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 9, 1)
)
ctpDPPeripheralStatusEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-MIB", "ctpPeripheralIndex"),
    (0, "CISCO-TELEPRESENCE-MIB", "ctpDPPeripheralIndex"),
)
if mibBuilder.loadTexts:
    ctpDPPeripheralStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctpDPPeripheralStatusEntry.setDescription("An entry contains information about one Telepresence DP peripheral.")
_CtpDPPeripheralIndex_Type = Unsigned32
_CtpDPPeripheralIndex_Object = MibTableColumn
ctpDPPeripheralIndex = _CtpDPPeripheralIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 9, 1, 1),
    _CtpDPPeripheralIndex_Type()
)
ctpDPPeripheralIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctpDPPeripheralIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpDPPeripheralIndex.setDescription("This object indicates a unique number for a peripheral DP. If no peripheral has more than one DP, this object will have value '1'.")
_CtpDPPeripheralCableStatus_Type = CtpPeripheralCableCode
_CtpDPPeripheralCableStatus_Object = MibTableColumn
ctpDPPeripheralCableStatus = _CtpDPPeripheralCableStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 9, 1, 2),
    _CtpDPPeripheralCableStatus_Type()
)
ctpDPPeripheralCableStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpDPPeripheralCableStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctpDPPeripheralCableStatus.setDescription("This object indicates the cable status of a peripheral which is attached to the system via Display Port interface. This object returns 'loose' if system detects cable is 'unplugged' but power is 'on'.")
_CtpDPPeripheralPowerStatus_Type = CtpPeripheralPowerCode
_CtpDPPeripheralPowerStatus_Object = MibTableColumn
ctpDPPeripheralPowerStatus = _CtpDPPeripheralPowerStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 2, 9, 1, 3),
    _CtpDPPeripheralPowerStatus_Type()
)
ctpDPPeripheralPowerStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpDPPeripheralPowerStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctpDPPeripheralPowerStatus.setDescription("This object indicates the power status of a peripheral which is attached to the system via Display Port interface. This object returns 'unknown' if system detects cable is 'unplugged'.")
_CtpEventHistory_ObjectIdentity = ObjectIdentity
ctpEventHistory = _CtpEventHistory_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3)
)


class _CtpPeripheralErrorHistTableSize_Type(Unsigned32):
    """Custom type ctpPeripheralErrorHistTableSize based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 500),
    )


_CtpPeripheralErrorHistTableSize_Type.__name__ = "Unsigned32"
_CtpPeripheralErrorHistTableSize_Object = MibScalar
ctpPeripheralErrorHistTableSize = _CtpPeripheralErrorHistTableSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3, 1),
    _CtpPeripheralErrorHistTableSize_Type()
)
ctpPeripheralErrorHistTableSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctpPeripheralErrorHistTableSize.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralErrorHistTableSize.setDescription("This object specifies the maximum number of entries that the ctpPeripheralErrorHistTable can contain. When the capacity of the ctpPeripheralErrorHistTable has reached the value specified by this object, then the agent deletes the oldest entity in order to accommodate the new entry. A value of '0' prevents any history from being retained. Some agents restrict the value of this object to be less than 500.")


class _CtpPeripheralErrorHistLastIndex_Type(Unsigned32):
    """Custom type ctpPeripheralErrorHistLastIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CtpPeripheralErrorHistLastIndex_Type.__name__ = "Unsigned32"
_CtpPeripheralErrorHistLastIndex_Object = MibScalar
ctpPeripheralErrorHistLastIndex = _CtpPeripheralErrorHistLastIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3, 2),
    _CtpPeripheralErrorHistLastIndex_Type()
)
ctpPeripheralErrorHistLastIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpPeripheralErrorHistLastIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralErrorHistLastIndex.setDescription("This object specifies the value of the ctpPeripheralErrorHistIndex object corresponding to the last entry added to the table by the agent. If the management application uses the notifications defined by this module, then it can poll this object to determine whether it has missed a notification sent by the agent.")
_CtpPeripheralErrorHistoryTable_Object = MibTable
ctpPeripheralErrorHistoryTable = _CtpPeripheralErrorHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3, 3)
)
if mibBuilder.loadTexts:
    ctpPeripheralErrorHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralErrorHistoryTable.setDescription("This table contains a history of the detected peripheral status changes. After a management agent restart, when sysUpTime is reset to zero, this table records all notifications until such time as it becomes full. Thereafter, it remains full by retaining the number of most recent notifications specified in ctpPeripheralErrorHistTableSize.")
_CtpPeripheralErrorHistoryEntry_Object = MibTableRow
ctpPeripheralErrorHistoryEntry = _CtpPeripheralErrorHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3, 3, 1)
)
ctpPeripheralErrorHistoryEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-MIB", "ctpPeripheralErrorHistoryIndex"),
)
if mibBuilder.loadTexts:
    ctpPeripheralErrorHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralErrorHistoryEntry.setDescription("An entry contains information about a Telepresence peripheral status changes.")


class _CtpPeripheralErrorHistoryIndex_Type(Unsigned32):
    """Custom type ctpPeripheralErrorHistoryIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CtpPeripheralErrorHistoryIndex_Type.__name__ = "Unsigned32"
_CtpPeripheralErrorHistoryIndex_Object = MibTableColumn
ctpPeripheralErrorHistoryIndex = _CtpPeripheralErrorHistoryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3, 3, 1, 1),
    _CtpPeripheralErrorHistoryIndex_Type()
)
ctpPeripheralErrorHistoryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctpPeripheralErrorHistoryIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralErrorHistoryIndex.setDescription("A unique non-zero integer value that identifies a CtpPeripheralErrorHistoryEntry in the table. The value of this index starts from '1' and monotonically increases for each peripheral error known to the agent. If the value of this object is '4294967295', the agent will use '1' as the value of the next detected peripheral status change.")
_CtpPeripheralErrorIndex_Type = Unsigned32
_CtpPeripheralErrorIndex_Object = MibTableColumn
ctpPeripheralErrorIndex = _CtpPeripheralErrorIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3, 3, 1, 2),
    _CtpPeripheralErrorIndex_Type()
)
ctpPeripheralErrorIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpPeripheralErrorIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralErrorIndex.setDescription("The object specifies the value of ctpPeripheralIndex of a peripheral which is in error state. This object is deprecated in favor of ctpPeripheralErrorDeviceCategory and ctpPeripheralErrorDeviceNumber.")
_CtpPeripheralErrorStatus_Type = CtpPeripheralStatusCode
_CtpPeripheralErrorStatus_Object = MibTableColumn
ctpPeripheralErrorStatus = _CtpPeripheralErrorStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3, 3, 1, 3),
    _CtpPeripheralErrorStatus_Type()
)
ctpPeripheralErrorStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpPeripheralErrorStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralErrorStatus.setDescription("This object specifies the peripheral status after its status changed.")
_CtpPeripheralErrorTimeStamp_Type = TimeStamp
_CtpPeripheralErrorTimeStamp_Object = MibTableColumn
ctpPeripheralErrorTimeStamp = _CtpPeripheralErrorTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3, 3, 1, 4),
    _CtpPeripheralErrorTimeStamp_Type()
)
ctpPeripheralErrorTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpPeripheralErrorTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralErrorTimeStamp.setDescription("This object specifies the value of the sysUpTime object at the time the notification was generated.")
_CtpPeripheralErrorDeviceCategory_Type = CtpPeripheralDeviceCategoryCode
_CtpPeripheralErrorDeviceCategory_Object = MibTableColumn
ctpPeripheralErrorDeviceCategory = _CtpPeripheralErrorDeviceCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3, 3, 1, 5),
    _CtpPeripheralErrorDeviceCategory_Type()
)
ctpPeripheralErrorDeviceCategory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpPeripheralErrorDeviceCategory.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralErrorDeviceCategory.setDescription("The object specifies peripheral device category after its status changed.")
_CtpPeripheralErrorDeviceNumber_Type = Unsigned32
_CtpPeripheralErrorDeviceNumber_Object = MibTableColumn
ctpPeripheralErrorDeviceNumber = _CtpPeripheralErrorDeviceNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3, 3, 1, 6),
    _CtpPeripheralErrorDeviceNumber_Type()
)
ctpPeripheralErrorDeviceNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpPeripheralErrorDeviceNumber.setStatus("current")
if mibBuilder.loadTexts:
    ctpPeripheralErrorDeviceNumber.setDescription("The object specifies peripheral device number after its status changed. Device number is unique within the same peripheral device category.")


class _CtpSysUserAuthFailHistTableSize_Type(Unsigned32):
    """Custom type ctpSysUserAuthFailHistTableSize based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 500),
    )


_CtpSysUserAuthFailHistTableSize_Type.__name__ = "Unsigned32"
_CtpSysUserAuthFailHistTableSize_Object = MibScalar
ctpSysUserAuthFailHistTableSize = _CtpSysUserAuthFailHistTableSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3, 4),
    _CtpSysUserAuthFailHistTableSize_Type()
)
ctpSysUserAuthFailHistTableSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailHistTableSize.setStatus("current")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailHistTableSize.setDescription("This object specifies the number of entries that the ctpSysUserAuthFailHistTable can contain. When the capacity of the ctpSysUserAuthFailHistTable has reached the value specified by this object, then the agent deletes the oldest entity in order to accommodate the new entry. A value of '0' prevents any history from being retained. Some agents restrict the value of this object to be less than 500.")


class _CtpSysUserAuthFailHistLastIndex_Type(Unsigned32):
    """Custom type ctpSysUserAuthFailHistLastIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CtpSysUserAuthFailHistLastIndex_Type.__name__ = "Unsigned32"
_CtpSysUserAuthFailHistLastIndex_Object = MibScalar
ctpSysUserAuthFailHistLastIndex = _CtpSysUserAuthFailHistLastIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3, 5),
    _CtpSysUserAuthFailHistLastIndex_Type()
)
ctpSysUserAuthFailHistLastIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailHistLastIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailHistLastIndex.setDescription("This object specifies the value of the ctpSysUserAuthFailHistIndex object corresponding to the last entry added to the table by the agent. If the management application uses the notifications defined by this module, then it can poll this object to determine whether it has missed a notification sent by the agent.")
_CtpSysUserAuthFailHistoryTable_Object = MibTable
ctpSysUserAuthFailHistoryTable = _CtpSysUserAuthFailHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3, 6)
)
if mibBuilder.loadTexts:
    ctpSysUserAuthFailHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailHistoryTable.setDescription("This table contains a history of detected user authentication failures. After a management agent restart, when sysUpTime is reset to zero, this table records all user authentication failure notifications until such time as it becomes full. Thereafter, it remains full by retaining the number of most recent notifications specified in ctpSysUserAuthFailHistTableSize.")
_CtpSysUserAuthFailHistoryEntry_Object = MibTableRow
ctpSysUserAuthFailHistoryEntry = _CtpSysUserAuthFailHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3, 6, 1)
)
ctpSysUserAuthFailHistoryEntry.setIndexNames(
    (0, "CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailHistoryIndex"),
)
if mibBuilder.loadTexts:
    ctpSysUserAuthFailHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailHistoryEntry.setDescription("An entry contains information about a Telepresence system user authentication failure.")


class _CtpSysUserAuthFailHistoryIndex_Type(Unsigned32):
    """Custom type ctpSysUserAuthFailHistoryIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CtpSysUserAuthFailHistoryIndex_Type.__name__ = "Unsigned32"
_CtpSysUserAuthFailHistoryIndex_Object = MibTableColumn
ctpSysUserAuthFailHistoryIndex = _CtpSysUserAuthFailHistoryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3, 6, 1, 1),
    _CtpSysUserAuthFailHistoryIndex_Type()
)
ctpSysUserAuthFailHistoryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailHistoryIndex.setStatus("current")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailHistoryIndex.setDescription("A unique non-zero integer value that identifies a CtpSysUserAuthFailHistoryEntry in the table. The value of this index starts from '1' and monotonically increases for each system authentication failure event known to the agent. If the value of this object is '4294967295', the agent will use '1' as the value of the next user authentication failure event.")
_CtpSysUserAuthFailSourceAddrType_Type = InetAddressType
_CtpSysUserAuthFailSourceAddrType_Object = MibTableColumn
ctpSysUserAuthFailSourceAddrType = _CtpSysUserAuthFailSourceAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3, 6, 1, 2),
    _CtpSysUserAuthFailSourceAddrType_Type()
)
ctpSysUserAuthFailSourceAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailSourceAddrType.setStatus("current")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailSourceAddrType.setDescription("The object specifies the type of address contained in the corresponding instance of ctpSysUserAuthFailSourceAddr.")
_CtpSysUserAuthFailSourceAddr_Type = InetAddress
_CtpSysUserAuthFailSourceAddr_Object = MibTableColumn
ctpSysUserAuthFailSourceAddr = _CtpSysUserAuthFailSourceAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3, 6, 1, 3),
    _CtpSysUserAuthFailSourceAddr_Type()
)
ctpSysUserAuthFailSourceAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailSourceAddr.setStatus("current")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailSourceAddr.setDescription("The object specifies the source address when the user authentication failure occurred, in the format given by the corresponding instance of ctpSysUserAuthFailSourceAddrType.")
_CtpSysUserAuthFailSourcePort_Type = Unsigned32
_CtpSysUserAuthFailSourcePort_Object = MibTableColumn
ctpSysUserAuthFailSourcePort = _CtpSysUserAuthFailSourcePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3, 6, 1, 4),
    _CtpSysUserAuthFailSourcePort_Type()
)
ctpSysUserAuthFailSourcePort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailSourcePort.setStatus("current")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailSourcePort.setDescription("The object specifies the source TCP/UDP port number when a user authentication failure occurred.")


class _CtpSysUserAuthFailUserName_Type(SnmpAdminString):
    """Custom type ctpSysUserAuthFailUserName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CtpSysUserAuthFailUserName_Type.__name__ = "SnmpAdminString"
_CtpSysUserAuthFailUserName_Object = MibTableColumn
ctpSysUserAuthFailUserName = _CtpSysUserAuthFailUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3, 6, 1, 5),
    _CtpSysUserAuthFailUserName_Type()
)
ctpSysUserAuthFailUserName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailUserName.setStatus("current")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailUserName.setDescription("The object specifies the user name which was used to gain system access when authentication failure occurred.")
_CtpSysUserAuthFailAccessProtocol_Type = CtpSystemAccessProtocol
_CtpSysUserAuthFailAccessProtocol_Object = MibTableColumn
ctpSysUserAuthFailAccessProtocol = _CtpSysUserAuthFailAccessProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3, 6, 1, 6),
    _CtpSysUserAuthFailAccessProtocol_Type()
)
ctpSysUserAuthFailAccessProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailAccessProtocol.setStatus("current")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailAccessProtocol.setDescription("This object specifies the access protocol when a user authentication failure occurred.")
_CtpSysUserAuthFailTimeStamp_Type = TimeStamp
_CtpSysUserAuthFailTimeStamp_Object = MibTableColumn
ctpSysUserAuthFailTimeStamp = _CtpSysUserAuthFailTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 1, 3, 6, 1, 7),
    _CtpSysUserAuthFailTimeStamp_Type()
)
ctpSysUserAuthFailTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    ctpSysUserAuthFailTimeStamp.setDescription("This object specifies the value of the sysUpTime object at the time the notification was generated.")
_CiscoTelepresenceMIBConform_ObjectIdentity = ObjectIdentity
ciscoTelepresenceMIBConform = _CiscoTelepresenceMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2)
)
_CiscoTelepresenceCompliances_ObjectIdentity = ObjectIdentity
ciscoTelepresenceCompliances = _CiscoTelepresenceCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2, 1)
)
_CiscoTelepresenceMIBGroups_ObjectIdentity = ObjectIdentity
ciscoTelepresenceMIBGroups = _CiscoTelepresenceMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2, 2)
)

# Managed Objects groups

ciscoTpConfigurationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2, 2, 1)
)
ciscoTpConfigurationGroup.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ctpPeripheralErrorNotifyEnable"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailNotifyEnable"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSystemReset"))
)
if mibBuilder.loadTexts:
    ciscoTpConfigurationGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoTpConfigurationGroup.setDescription("A collection of objects providing the notification configuration and system reset. ciscoTpConfigurationGroup object is superseded by ciscoTpConfigurationGroupR01.")

ciscoTpPeripheralStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2, 2, 2)
)
ciscoTpPeripheralStatusGroup.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ctpPeripheralDescription"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralStatus"),
        ("CISCO-TELEPRESENCE-MIB", "ctpEtherPeripheralIfIndex"),
        ("CISCO-TELEPRESENCE-MIB", "ctpEtherPeripheralAddrType"),
        ("CISCO-TELEPRESENCE-MIB", "ctpEtherPeripheralAddr"),
        ("CISCO-TELEPRESENCE-MIB", "ctpEtherPeripheralStatus"),
        ("CISCO-TELEPRESENCE-MIB", "ctpHDMIPeripheralCableStatus"),
        ("CISCO-TELEPRESENCE-MIB", "ctpHDMIPeripheralPowerStatus"),
        ("CISCO-TELEPRESENCE-MIB", "ctpDVIPeripheralCableStatus"))
)
if mibBuilder.loadTexts:
    ciscoTpPeripheralStatusGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoTpPeripheralStatusGroup.setDescription("A collection of objects providing the Telepresence peripheral information. ciscoTpPeripheralStatusGroup object is superseded by ciscoTpPeripheralStatusGroupR01.")

ciscoTpEventHistoryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2, 2, 3)
)
ciscoTpEventHistoryGroup.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ctpPeripheralErrorHistTableSize"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralErrorHistLastIndex"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralErrorIndex"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralErrorStatus"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralErrorTimeStamp"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailHistTableSize"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailHistLastIndex"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailSourceAddrType"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailSourceAddr"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailSourcePort"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailUserName"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailAccessProtocol"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailTimeStamp"))
)
if mibBuilder.loadTexts:
    ciscoTpEventHistoryGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoTpEventHistoryGroup.setDescription("A collection of managed objects providing notification event history information. ciscoTpEventHistoryGroup object is superseded by ciscoTpEventHistoryGroupR01.")

ciscoTpRS232PeripheralStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2, 2, 5)
)
ciscoTpRS232PeripheralStatusGroup.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ctpRS232PortIndex"),
        ("CISCO-TELEPRESENCE-MIB", "ctpRS232PeripheralConnStatus"))
)
if mibBuilder.loadTexts:
    ciscoTpRS232PeripheralStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTpRS232PeripheralStatusGroup.setDescription("A collection of objects providing the information about Telepresence peripheral which is connected via RS232.")

ciscoTpPeripheralAttributeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2, 2, 6)
)
ciscoTpPeripheralAttributeGroup.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ctpPeripheralAttributeDescr"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralAttributeValue"))
)
if mibBuilder.loadTexts:
    ciscoTpPeripheralAttributeGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTpPeripheralAttributeGroup.setDescription("A collection of managed objects providing peripheral attribute information.")

ciscoTpPeripheralStatusGroupR01 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2, 2, 7)
)
ciscoTpPeripheralStatusGroupR01.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ctpPeripheralDescription"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralStatus"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralDeviceCategory"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralDeviceNumber"),
        ("CISCO-TELEPRESENCE-MIB", "ctpEtherPeripheralIfIndex"),
        ("CISCO-TELEPRESENCE-MIB", "ctpEtherPeripheralAddrType"),
        ("CISCO-TELEPRESENCE-MIB", "ctpEtherPeripheralAddr"),
        ("CISCO-TELEPRESENCE-MIB", "ctpEtherPeripheralStatus"),
        ("CISCO-TELEPRESENCE-MIB", "ctpHDMIPeripheralCableStatus"),
        ("CISCO-TELEPRESENCE-MIB", "ctpHDMIPeripheralPowerStatus"),
        ("CISCO-TELEPRESENCE-MIB", "ctpDVIPeripheralCableStatus"))
)
if mibBuilder.loadTexts:
    ciscoTpPeripheralStatusGroupR01.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoTpPeripheralStatusGroupR01.setDescription("A collection of objects providing the Telepresence peripheral information. ciscoTpPeripheralStatusGroupR01 object is superseded by ciscoTpPeripheralStatusGroupR02.")

ciscoTpEventHistoryGroupR01 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2, 2, 8)
)
ciscoTpEventHistoryGroupR01.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ctpPeripheralErrorHistTableSize"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralErrorHistLastIndex"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralErrorIndex"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralErrorStatus"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralErrorTimeStamp"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralErrorDeviceCategory"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralErrorDeviceNumber"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailHistTableSize"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailHistLastIndex"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailSourceAddrType"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailSourceAddr"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailSourcePort"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailUserName"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailAccessProtocol"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailTimeStamp"))
)
if mibBuilder.loadTexts:
    ciscoTpEventHistoryGroupR01.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTpEventHistoryGroupR01.setDescription("A collection of managed objects providing notification event history information.")

ciscoTpConfigurationGroupR01 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2, 2, 10)
)
ciscoTpConfigurationGroupR01.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailNotifyEnable"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSystemReset"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeriStatusChangeNotifyEnable"))
)
if mibBuilder.loadTexts:
    ciscoTpConfigurationGroupR01.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTpConfigurationGroupR01.setDescription("A collection of objects providing the notification configuration and system reset.")

ciscoTpPeripheralStatusGroupR02 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2, 2, 11)
)
ciscoTpPeripheralStatusGroupR02.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ctpPeripheralDescription"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralStatus"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralDeviceCategory"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralDeviceNumber"),
        ("CISCO-TELEPRESENCE-MIB", "ctpEtherPeripheralIfIndex"),
        ("CISCO-TELEPRESENCE-MIB", "ctpEtherPeripheralAddrType"),
        ("CISCO-TELEPRESENCE-MIB", "ctpEtherPeripheralAddr"),
        ("CISCO-TELEPRESENCE-MIB", "ctpEtherPeripheralStatus"),
        ("CISCO-TELEPRESENCE-MIB", "ctpHDMIPeripheralCableStatus"),
        ("CISCO-TELEPRESENCE-MIB", "ctpHDMIPeripheralPowerStatus"),
        ("CISCO-TELEPRESENCE-MIB", "ctpDVIPeripheralCableStatus"),
        ("CISCO-TELEPRESENCE-MIB", "ctpUSBPeripheralCableStatus"),
        ("CISCO-TELEPRESENCE-MIB", "ctpUSBPeripheralPowerStatus"),
        ("CISCO-TELEPRESENCE-MIB", "ctpUSBPeripheralPortType"),
        ("CISCO-TELEPRESENCE-MIB", "ctpUSBPeripheralPortRate"),
        ("CISCO-TELEPRESENCE-MIB", "ctp802dot11PeripheralIfIndex"),
        ("CISCO-TELEPRESENCE-MIB", "ctp802dot11PeripheralAddrType"),
        ("CISCO-TELEPRESENCE-MIB", "ctp802dot11PeripheralAddr"),
        ("CISCO-TELEPRESENCE-MIB", "ctp802dot11PeripheralLinkStrength"),
        ("CISCO-TELEPRESENCE-MIB", "ctp802dot11PeripheralLinkStatus"))
)
if mibBuilder.loadTexts:
    ciscoTpPeripheralStatusGroupR02.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTpPeripheralStatusGroupR02.setDescription("A collection of objects providing the Telepresence peripheral information.")

ciscoTpConfigurationGroupR02 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2, 2, 12)
)
ciscoTpConfigurationGroupR02.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ctpVlanId"),
        ("CISCO-TELEPRESENCE-MIB", "ctpDefaultGateway"),
        ("CISCO-TELEPRESENCE-MIB", "ctpDefaultGatewayAddrType"))
)
if mibBuilder.loadTexts:
    ciscoTpConfigurationGroupR02.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTpConfigurationGroupR02.setDescription("A collection of objects providing network configurations.")

ciscoTpDPPeripheralStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2, 2, 13)
)
ciscoTpDPPeripheralStatusGroup.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ctpDPPeripheralCableStatus"),
        ("CISCO-TELEPRESENCE-MIB", "ctpDPPeripheralPowerStatus"))
)
if mibBuilder.loadTexts:
    ciscoTpDPPeripheralStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTpDPPeripheralStatusGroup.setDescription("A collection of objects providing the information about Telepresence peripheral which is connected via Display Port.")


# Notification objects

ctpPeripheralErrorNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 0, 1)
)
ctpPeripheralErrorNotification.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ctpPeripheralErrorIndex"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralErrorStatus"))
)
if mibBuilder.loadTexts:
    ctpPeripheralErrorNotification.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ctpPeripheralErrorNotification.setDescription("This notification is sent when a peripheral error is detected. This notification is deprecated in favor of ctpPeriStatusChangeNotification. ctpPeripheralErrorNotification object is superseded by ctpPeriStatusChangeNotification.")

ctpSysUserAuthFailNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 0, 2)
)
ctpSysUserAuthFailNotification.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailSourceAddrType"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailSourceAddr"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailSourcePort"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailUserName"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailAccessProtocol"))
)
if mibBuilder.loadTexts:
    ctpSysUserAuthFailNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctpSysUserAuthFailNotification.setDescription("This notification is sent when a user authentication failure via a Telepresence supported access protocol is detected.")

ctpPeriStatusChangeNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 0, 3)
)
ctpPeriStatusChangeNotification.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ctpPeripheralErrorIndex"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralErrorDeviceCategory"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralErrorDeviceNumber"),
        ("CISCO-TELEPRESENCE-MIB", "ctpPeripheralErrorStatus"))
)
if mibBuilder.loadTexts:
    ctpPeriStatusChangeNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctpPeriStatusChangeNotification.setDescription("This notification is sent when a peripheral status is changed.")


# Notifications groups

ciscoTpNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2, 2, 4)
)
ciscoTpNotificationGroup.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ctpPeripheralErrorNotification"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailNotification"))
)
if mibBuilder.loadTexts:
    ciscoTpNotificationGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoTpNotificationGroup.setDescription("A collection of Telepresence system notifications. ciscoTpNotificationGroup object is superseded by ciscoTpNotificationGroupR01.")

ciscoTpNotificationGroupR01 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2, 2, 9)
)
ciscoTpNotificationGroupR01.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ctpPeriStatusChangeNotification"),
        ("CISCO-TELEPRESENCE-MIB", "ctpSysUserAuthFailNotification"))
)
if mibBuilder.loadTexts:
    ciscoTpNotificationGroupR01.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTpNotificationGroupR01.setDescription("A collection of Telepresence system notifications.")


# Agent capabilities


# Module compliance

ciscoTelepresenceCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2, 1, 1)
)
ciscoTelepresenceCompliance.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ciscoTpConfigurationGroup"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpPeripheralStatusGroup"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpEventHistoryGroup"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoTelepresenceCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoTelepresenceCompliance.setDescription("The compliance statement for entities which implement the Cisco Telepresence MIB.")

ciscoTelepresenceComplianceR01 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2, 1, 2)
)
ciscoTelepresenceComplianceR01.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ciscoTpConfigurationGroup"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpPeripheralStatusGroup"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpEventHistoryGroup"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpNotificationGroup"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpRS232PeripheralStatusGroup"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpPeripheralAttributeGroup"))
)
if mibBuilder.loadTexts:
    ciscoTelepresenceComplianceR01.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoTelepresenceComplianceR01.setDescription("The compliance statement for entities which implement the Cisco Telepresence MIB.")

ciscoTelepresenceComplianceR02 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2, 1, 3)
)
ciscoTelepresenceComplianceR02.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ciscoTpConfigurationGroupR01"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpPeripheralStatusGroupR01"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpEventHistoryGroupR01"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpNotificationGroupR01"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpRS232PeripheralStatusGroup"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpPeripheralAttributeGroup"))
)
if mibBuilder.loadTexts:
    ciscoTelepresenceComplianceR02.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoTelepresenceComplianceR02.setDescription("The compliance statement for entities which implement the Cisco Telepresence MIB.")

ciscoTelepresenceComplianceR03 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2, 1, 4)
)
ciscoTelepresenceComplianceR03.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ciscoTpConfigurationGroupR01"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpPeripheralStatusGroupR02"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpEventHistoryGroupR01"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpNotificationGroupR01"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpRS232PeripheralStatusGroup"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpPeripheralAttributeGroup"))
)
if mibBuilder.loadTexts:
    ciscoTelepresenceComplianceR03.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoTelepresenceComplianceR03.setDescription("The compliance statement for entities which implement the Cisco Telepresence MIB.")

ciscoTelepresenceComplianceR04 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2, 1, 5)
)
ciscoTelepresenceComplianceR04.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ciscoTpConfigurationGroupR01"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpConfigurationGroupR02"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpPeripheralStatusGroupR02"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpEventHistoryGroupR01"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpNotificationGroupR01"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpRS232PeripheralStatusGroup"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpPeripheralAttributeGroup"))
)
if mibBuilder.loadTexts:
    ciscoTelepresenceComplianceR04.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoTelepresenceComplianceR04.setDescription("The compliance statement for entities which implement the Cisco Telepresence MIB.")

ciscoTelepresenceComplianceR05 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 643, 2, 1, 6)
)
ciscoTelepresenceComplianceR05.setObjects(
      *(("CISCO-TELEPRESENCE-MIB", "ciscoTpConfigurationGroupR01"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpConfigurationGroupR02"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpPeripheralStatusGroupR02"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpEventHistoryGroupR01"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpNotificationGroupR01"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpDPPeripheralStatusGroup"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpRS232PeripheralStatusGroup"),
        ("CISCO-TELEPRESENCE-MIB", "ciscoTpPeripheralAttributeGroup"))
)
if mibBuilder.loadTexts:
    ciscoTelepresenceComplianceR05.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTelepresenceComplianceR05.setDescription("The compliance statement for entities which implement the Cisco Telepresence MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-TELEPRESENCE-MIB",
    **{"CtpSystemResetMode": CtpSystemResetMode,
       "CtpPeripheralCableCode": CtpPeripheralCableCode,
       "CtpPeripheralPowerCode": CtpPeripheralPowerCode,
       "CtpPeripheralStatusCode": CtpPeripheralStatusCode,
       "CtpSystemAccessProtocol": CtpSystemAccessProtocol,
       "CtpPeripheralDeviceCategoryCode": CtpPeripheralDeviceCategoryCode,
       "ciscoTelepresenceMIB": ciscoTelepresenceMIB,
       "ciscoTelepresenceMIBNotifs": ciscoTelepresenceMIBNotifs,
       "ctpPeripheralErrorNotification": ctpPeripheralErrorNotification,
       "ctpSysUserAuthFailNotification": ctpSysUserAuthFailNotification,
       "ctpPeriStatusChangeNotification": ctpPeriStatusChangeNotification,
       "ciscoTelepresenceMIBObjects": ciscoTelepresenceMIBObjects,
       "ctpObjects": ctpObjects,
       "ctpPeripheralErrorNotifyEnable": ctpPeripheralErrorNotifyEnable,
       "ctpSysUserAuthFailNotifyEnable": ctpSysUserAuthFailNotifyEnable,
       "ctpSystemReset": ctpSystemReset,
       "ctpPeriStatusChangeNotifyEnable": ctpPeriStatusChangeNotifyEnable,
       "ctpVlanId": ctpVlanId,
       "ctpDefaultGatewayAddrType": ctpDefaultGatewayAddrType,
       "ctpDefaultGateway": ctpDefaultGateway,
       "ctpPeripheralStatusObjects": ctpPeripheralStatusObjects,
       "ctpPeripheralStatusTable": ctpPeripheralStatusTable,
       "ctpPeripheralStatusEntry": ctpPeripheralStatusEntry,
       "ctpPeripheralIndex": ctpPeripheralIndex,
       "ctpPeripheralDescription": ctpPeripheralDescription,
       "ctpPeripheralStatus": ctpPeripheralStatus,
       "ctpPeripheralDeviceCategory": ctpPeripheralDeviceCategory,
       "ctpPeripheralDeviceNumber": ctpPeripheralDeviceNumber,
       "ctpEtherPeripheralStatusTable": ctpEtherPeripheralStatusTable,
       "ctpEtherPeripheralStatusEntry": ctpEtherPeripheralStatusEntry,
       "ctpEtherPeripheralIndex": ctpEtherPeripheralIndex,
       "ctpEtherPeripheralIfIndex": ctpEtherPeripheralIfIndex,
       "ctpEtherPeripheralAddrType": ctpEtherPeripheralAddrType,
       "ctpEtherPeripheralAddr": ctpEtherPeripheralAddr,
       "ctpEtherPeripheralStatus": ctpEtherPeripheralStatus,
       "ctpHDMIPeripheralStatusTable": ctpHDMIPeripheralStatusTable,
       "ctpHDMIPeripheralStatusEntry": ctpHDMIPeripheralStatusEntry,
       "ctpHDMIPeripheralIndex": ctpHDMIPeripheralIndex,
       "ctpHDMIPeripheralCableStatus": ctpHDMIPeripheralCableStatus,
       "ctpHDMIPeripheralPowerStatus": ctpHDMIPeripheralPowerStatus,
       "ctpDVIPeripheralStatusTable": ctpDVIPeripheralStatusTable,
       "ctpDVIPeripheralStatusEntry": ctpDVIPeripheralStatusEntry,
       "ctpDVIPeripheralIndex": ctpDVIPeripheralIndex,
       "ctpDVIPeripheralCableStatus": ctpDVIPeripheralCableStatus,
       "ctpRS232PeripheralStatusTable": ctpRS232PeripheralStatusTable,
       "ctpRS232PeripheralStatusEntry": ctpRS232PeripheralStatusEntry,
       "ctpRS232PeripheralIndex": ctpRS232PeripheralIndex,
       "ctpRS232PortIndex": ctpRS232PortIndex,
       "ctpRS232PeripheralConnStatus": ctpRS232PeripheralConnStatus,
       "ctpPeripheralAttributeTable": ctpPeripheralAttributeTable,
       "ctpPeripheralAttributeEntry": ctpPeripheralAttributeEntry,
       "ctpPeripheralAttributeIndex": ctpPeripheralAttributeIndex,
       "ctpPeripheralAttributeDescr": ctpPeripheralAttributeDescr,
       "ctpPeripheralAttributeValue": ctpPeripheralAttributeValue,
       "ctpUSBPeripheralStatusTable": ctpUSBPeripheralStatusTable,
       "ctpUSBPeripheralStatusEntry": ctpUSBPeripheralStatusEntry,
       "ctpUSBPeripheralIndex": ctpUSBPeripheralIndex,
       "ctpUSBPeripheralCableStatus": ctpUSBPeripheralCableStatus,
       "ctpUSBPeripheralPowerStatus": ctpUSBPeripheralPowerStatus,
       "ctpUSBPeripheralPortType": ctpUSBPeripheralPortType,
       "ctpUSBPeripheralPortRate": ctpUSBPeripheralPortRate,
       "ctp802dot11PeripheralStatusTable": ctp802dot11PeripheralStatusTable,
       "ctp802dot11PeripheralStatusEntry": ctp802dot11PeripheralStatusEntry,
       "ctp802dot11PeripheralIndex": ctp802dot11PeripheralIndex,
       "ctp802dot11PeripheralIfIndex": ctp802dot11PeripheralIfIndex,
       "ctp802dot11PeripheralAddrType": ctp802dot11PeripheralAddrType,
       "ctp802dot11PeripheralAddr": ctp802dot11PeripheralAddr,
       "ctp802dot11PeripheralLinkStrength": ctp802dot11PeripheralLinkStrength,
       "ctp802dot11PeripheralLinkStatus": ctp802dot11PeripheralLinkStatus,
       "ctpDPPeripheralStatusTable": ctpDPPeripheralStatusTable,
       "ctpDPPeripheralStatusEntry": ctpDPPeripheralStatusEntry,
       "ctpDPPeripheralIndex": ctpDPPeripheralIndex,
       "ctpDPPeripheralCableStatus": ctpDPPeripheralCableStatus,
       "ctpDPPeripheralPowerStatus": ctpDPPeripheralPowerStatus,
       "ctpEventHistory": ctpEventHistory,
       "ctpPeripheralErrorHistTableSize": ctpPeripheralErrorHistTableSize,
       "ctpPeripheralErrorHistLastIndex": ctpPeripheralErrorHistLastIndex,
       "ctpPeripheralErrorHistoryTable": ctpPeripheralErrorHistoryTable,
       "ctpPeripheralErrorHistoryEntry": ctpPeripheralErrorHistoryEntry,
       "ctpPeripheralErrorHistoryIndex": ctpPeripheralErrorHistoryIndex,
       "ctpPeripheralErrorIndex": ctpPeripheralErrorIndex,
       "ctpPeripheralErrorStatus": ctpPeripheralErrorStatus,
       "ctpPeripheralErrorTimeStamp": ctpPeripheralErrorTimeStamp,
       "ctpPeripheralErrorDeviceCategory": ctpPeripheralErrorDeviceCategory,
       "ctpPeripheralErrorDeviceNumber": ctpPeripheralErrorDeviceNumber,
       "ctpSysUserAuthFailHistTableSize": ctpSysUserAuthFailHistTableSize,
       "ctpSysUserAuthFailHistLastIndex": ctpSysUserAuthFailHistLastIndex,
       "ctpSysUserAuthFailHistoryTable": ctpSysUserAuthFailHistoryTable,
       "ctpSysUserAuthFailHistoryEntry": ctpSysUserAuthFailHistoryEntry,
       "ctpSysUserAuthFailHistoryIndex": ctpSysUserAuthFailHistoryIndex,
       "ctpSysUserAuthFailSourceAddrType": ctpSysUserAuthFailSourceAddrType,
       "ctpSysUserAuthFailSourceAddr": ctpSysUserAuthFailSourceAddr,
       "ctpSysUserAuthFailSourcePort": ctpSysUserAuthFailSourcePort,
       "ctpSysUserAuthFailUserName": ctpSysUserAuthFailUserName,
       "ctpSysUserAuthFailAccessProtocol": ctpSysUserAuthFailAccessProtocol,
       "ctpSysUserAuthFailTimeStamp": ctpSysUserAuthFailTimeStamp,
       "ciscoTelepresenceMIBConform": ciscoTelepresenceMIBConform,
       "ciscoTelepresenceCompliances": ciscoTelepresenceCompliances,
       "ciscoTelepresenceCompliance": ciscoTelepresenceCompliance,
       "ciscoTelepresenceComplianceR01": ciscoTelepresenceComplianceR01,
       "ciscoTelepresenceComplianceR02": ciscoTelepresenceComplianceR02,
       "ciscoTelepresenceComplianceR03": ciscoTelepresenceComplianceR03,
       "ciscoTelepresenceComplianceR04": ciscoTelepresenceComplianceR04,
       "ciscoTelepresenceComplianceR05": ciscoTelepresenceComplianceR05,
       "ciscoTelepresenceMIBGroups": ciscoTelepresenceMIBGroups,
       "ciscoTpConfigurationGroup": ciscoTpConfigurationGroup,
       "ciscoTpPeripheralStatusGroup": ciscoTpPeripheralStatusGroup,
       "ciscoTpEventHistoryGroup": ciscoTpEventHistoryGroup,
       "ciscoTpNotificationGroup": ciscoTpNotificationGroup,
       "ciscoTpRS232PeripheralStatusGroup": ciscoTpRS232PeripheralStatusGroup,
       "ciscoTpPeripheralAttributeGroup": ciscoTpPeripheralAttributeGroup,
       "ciscoTpPeripheralStatusGroupR01": ciscoTpPeripheralStatusGroupR01,
       "ciscoTpEventHistoryGroupR01": ciscoTpEventHistoryGroupR01,
       "ciscoTpNotificationGroupR01": ciscoTpNotificationGroupR01,
       "ciscoTpConfigurationGroupR01": ciscoTpConfigurationGroupR01,
       "ciscoTpPeripheralStatusGroupR02": ciscoTpPeripheralStatusGroupR02,
       "ciscoTpConfigurationGroupR02": ciscoTpConfigurationGroupR02,
       "ciscoTpDPPeripheralStatusGroup": ciscoTpDPPeripheralStatusGroup}
)
