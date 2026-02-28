# SNMP MIB module (CISCO-LATITUDE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LATITUDE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:42:13 2026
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
 enterprises,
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
    "enterprises",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

latitudeComm = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 7185)
)
if mibBuilder.loadTexts:
    latitudeComm.setRevisions(
        ("2004-08-16 00:00",)
    )
if mibBuilder.loadTexts:
    latitudeComm.setLastUpdated("200408160000Z")
if mibBuilder.loadTexts:
    latitudeComm.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    latitudeComm.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cse-meetingplace@cisco.com")
if mibBuilder.loadTexts:
    latitudeComm.setDescription("The MIB module for the managment of Cisco Latitude MeetingPlace conferencing solution. MeetignPlace MIB traps are generated under the following conditions. - T1 status - Gateway System Integrity - Major hardware alarm - Minor hardware alarm - Major software alarm - Minor software alarm Each major and minor hardware and software notification includes an integer alarm code that indicates which software module and server reported the alarm. For hardware alarms, four additional codes identify the device type, the device address, slot number, and port number.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_LatitudeReg_ObjectIdentity = ObjectIdentity
latitudeReg = _LatitudeReg_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 7185, 1)
)
_LatitudeModules_ObjectIdentity = ObjectIdentity
latitudeModules = _LatitudeModules_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 7185, 1, 1)
)
_LatitudeGeneric_ObjectIdentity = ObjectIdentity
latitudeGeneric = _LatitudeGeneric_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 7185, 2)
)
_LatitudeProducts_ObjectIdentity = ObjectIdentity
latitudeProducts = _LatitudeProducts_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 7185, 3)
)
_Meetingplace_ObjectIdentity = ObjectIdentity
meetingplace = _Meetingplace_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1)
)
_MeetingplaceConfs_ObjectIdentity = ObjectIdentity
meetingplaceConfs = _MeetingplaceConfs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 1)
)
_CiscoLatitudeMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoLatitudeMIBCompliances = _CiscoLatitudeMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 1, 1)
)
_CiscoLatitudeMIBGroups_ObjectIdentity = ObjectIdentity
ciscoLatitudeMIBGroups = _CiscoLatitudeMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 1, 2)
)
_MeetingplaceObjs_ObjectIdentity = ObjectIdentity
meetingplaceObjs = _MeetingplaceObjs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 2)
)
_MeetingplaceEvents_ObjectIdentity = ObjectIdentity
meetingplaceEvents = _MeetingplaceEvents_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 3)
)
_MeetingplaceEventsV2_ObjectIdentity = ObjectIdentity
meetingplaceEventsV2 = _MeetingplaceEventsV2_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 3, 0)
)


class _MpExCode_Type(Integer32):
    """Custom type mpExCode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 254),
    )


_MpExCode_Type.__name__ = "Integer32"
_MpExCode_Object = MibScalar
mpExCode = _MpExCode_Object(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 3, 1),
    _MpExCode_Type()
)
mpExCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpExCode.setStatus("current")
if mibBuilder.loadTexts:
    mpExCode.setDescription("MeetingPlace Exception Code. This is the primary code associated with each MeetingPlace exception condition. The mpAlarmDesc OID will provide a textual description of the exception code. Refer to the MeetingPlace System Managers Guide for more details.")


class _MpSysUnit_Type(Integer32):
    """Custom type mpSysUnit based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 254),
    )


_MpSysUnit_Type.__name__ = "Integer32"
_MpSysUnit_Object = MibScalar
mpSysUnit = _MpSysUnit_Object(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 3, 2),
    _MpSysUnit_Type()
)
mpSysUnit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpSysUnit.setStatus("current")
if mibBuilder.loadTexts:
    mpSysUnit.setDescription("MeetingPlace Server Unit Number. This is the unit (server) number of the server that reported the exception.")


class _MpHwDev_Type(Integer32):
    """Custom type mpHwDev based on Integer32"""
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
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19)
        )
    )
    namedValues = NamedValues(
        *(("mpTemperature", 1),
          ("mpPowerSupply", 2),
          ("mpSerialPort", 3),
          ("mpTapeDrive", 4),
          ("mpHardDrive", 5),
          ("mpDisketteDrive", 6),
          ("mpEthernet", 7),
          ("mpModem", 8),
          ("mpSystemMisc", 9),
          ("mpDSPMSC", 10),
          ("mpDSPPRC", 11),
          ("mpT1Blade", 12),
          ("mpAnalogBlade", 13),
          ("mpT1Network", 14),
          ("mpSystemIntegrityCard", 15),
          ("mpMainMemory", 16),
          ("mpE1Blade", 17),
          ("mpE1Network", 18),
          ("mpVoIPBlade", 19))
    )


_MpHwDev_Type.__name__ = "Integer32"
_MpHwDev_Object = MibScalar
mpHwDev = _MpHwDev_Object(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 3, 3),
    _MpHwDev_Type()
)
mpHwDev.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpHwDev.setStatus("current")
if mibBuilder.loadTexts:
    mpHwDev.setDescription("MeetingPlace Hardware Device Code. This defines the class of device that generated a hardware fault. 'mpTemperature' - Temperature Sensor 'mpPowerSupply' - Power Supply 'mpSerialPort' - Serial Port 'mpTapeDrive' - Tape Drive 'mpHardDrive' - Hard Drive 'mpDisketteDrive' - Diskette Drive 'mpEthernet' - Ethernet Port 'mpModem' - Modem Port 'mpSystemMisc' - System Misc 'mpDSPMSC' - Master Switch Controller 'mpDSPPRC' - Port Resource Card 'mpT1Blade' - T1 Blade 'mpAnalogBlade' - Analog Blade 'mpT1Network' - T1 Network Interface 'mpSystemIntegrityCard' - System Integrity Card 'mpMainMemory' - Main Memory 'mpE1Blade' - E1 Blade 'mpE1Network' - E1 Network Interface 'mpVoIPBlade' - VoIP Blade ")


class _MpHwUnit_Type(Integer32):
    """Custom type mpHwUnit based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 254),
    )


_MpHwUnit_Type.__name__ = "Integer32"
_MpHwUnit_Object = MibScalar
mpHwUnit = _MpHwUnit_Object(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 3, 4),
    _MpHwUnit_Type()
)
mpHwUnit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpHwUnit.setStatus("current")
if mibBuilder.loadTexts:
    mpHwUnit.setDescription("MeetingPlace Hardware Device Unit Number. This is the unit number of the hardware device that generated a fault. For a disk this would be the SCSI ID. For a blade this would the the logical card number as defined in the system configuration.")


class _MpHwSlot_Type(Integer32):
    """Custom type mpHwSlot based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 254),
    )


_MpHwSlot_Type.__name__ = "Integer32"
_MpHwSlot_Object = MibScalar
mpHwSlot = _MpHwSlot_Object(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 3, 5),
    _MpHwSlot_Type()
)
mpHwSlot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpHwSlot.setStatus("current")
if mibBuilder.loadTexts:
    mpHwSlot.setDescription("MeetingPlace Hardware Device Slot Number. This is the location of the hardware device that generated a fault. For a blade this would be the slot number.")


class _MpHwPort_Type(Integer32):
    """Custom type mpHwPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 254),
    )


_MpHwPort_Type.__name__ = "Integer32"
_MpHwPort_Object = MibScalar
mpHwPort = _MpHwPort_Object(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 3, 6),
    _MpHwPort_Type()
)
mpHwPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpHwPort.setStatus("current")
if mibBuilder.loadTexts:
    mpHwPort.setDescription("MeetingPlace Hardware Device Port Number. This is the logical port number associated with a hardware fault. For a T1 alarm, this is the logical span number.")


class _MpAlarmDesc_Type(DisplayString):
    """Custom type mpAlarmDesc based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_MpAlarmDesc_Type.__name__ = "DisplayString"
_MpAlarmDesc_Object = MibScalar
mpAlarmDesc = _MpAlarmDesc_Object(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 3, 7),
    _MpAlarmDesc_Type()
)
mpAlarmDesc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mpAlarmDesc.setStatus("current")
if mibBuilder.loadTexts:
    mpAlarmDesc.setDescription("MeetingPlace Alarm Description. This is a one-line text description of the exception condition. It comprises a string indexed by the exception code filled in with context-specific values.")

# Managed Objects groups

ciscoLatitudeAlarmGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 1, 2, 1)
)
ciscoLatitudeAlarmGroupRev1.setObjects(
      *(("CISCO-LATITUDE-MIB", "mpExCode"),
        ("CISCO-LATITUDE-MIB", "mpSysUnit"),
        ("CISCO-LATITUDE-MIB", "mpHwDev"),
        ("CISCO-LATITUDE-MIB", "mpHwUnit"),
        ("CISCO-LATITUDE-MIB", "mpHwSlot"),
        ("CISCO-LATITUDE-MIB", "mpHwPort"),
        ("CISCO-LATITUDE-MIB", "mpAlarmDesc"))
)
if mibBuilder.loadTexts:
    ciscoLatitudeAlarmGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLatitudeAlarmGroupRev1.setDescription("Alarms objects within MeetingPlace.")


# Notification objects

mpT1Down = NotificationType(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 3, 0, 1)
)
if mibBuilder.loadTexts:
    mpT1Down.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mpT1Down.setDescription("MeetingPlace T1 Down Alarm. This indicates generically there is a problem with a telephony port. There are several possible alarm conditions that will generate this trap. This is from Release 4.3.")

mpGWSimAlarm = NotificationType(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 3, 0, 2)
)
if mibBuilder.loadTexts:
    mpGWSimAlarm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mpGWSimAlarm.setDescription("MeetingPlace Gateway Alarm. This indicates an alarm generated by a MeetingPlace gateway. There are several alarms that will generate this trap. This is from Release 4.3")

mpMajHwAlarm = NotificationType(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 3, 0, 3)
)
mpMajHwAlarm.setObjects(
      *(("CISCO-LATITUDE-MIB", "mpExCode"),
        ("CISCO-LATITUDE-MIB", "mpSysUnit"),
        ("CISCO-LATITUDE-MIB", "mpHwDev"),
        ("CISCO-LATITUDE-MIB", "mpHwUnit"),
        ("CISCO-LATITUDE-MIB", "mpHwSlot"),
        ("CISCO-LATITUDE-MIB", "mpHwPort"))
)
if mibBuilder.loadTexts:
    mpMajHwAlarm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mpMajHwAlarm.setDescription("MeetingPlace Major Hardware Alarm. This is generated any time MeetingPlace reports a major hardware alarm.")

mpMinHwAlarm = NotificationType(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 3, 0, 4)
)
mpMinHwAlarm.setObjects(
      *(("CISCO-LATITUDE-MIB", "mpExCode"),
        ("CISCO-LATITUDE-MIB", "mpSysUnit"),
        ("CISCO-LATITUDE-MIB", "mpHwDev"),
        ("CISCO-LATITUDE-MIB", "mpHwUnit"),
        ("CISCO-LATITUDE-MIB", "mpHwSlot"),
        ("CISCO-LATITUDE-MIB", "mpHwPort"))
)
if mibBuilder.loadTexts:
    mpMinHwAlarm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mpMinHwAlarm.setDescription("MeetingPlace Minor Hardware Alarm. This is generated any time MeetingPlace reports a minor hardware alarm.")

mpMajSwAlarm = NotificationType(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 3, 0, 5)
)
mpMajSwAlarm.setObjects(
      *(("CISCO-LATITUDE-MIB", "mpExCode"),
        ("CISCO-LATITUDE-MIB", "mpSysUnit"),
        ("CISCO-LATITUDE-MIB", "mpAlarmDesc"))
)
if mibBuilder.loadTexts:
    mpMajSwAlarm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mpMajSwAlarm.setDescription("MeetingPlace Major Software Alarm. This is generated any time MeetingPlace reports a major software alarm.")

mpMinSwAlarm = NotificationType(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 3, 0, 6)
)
mpMinSwAlarm.setObjects(
      *(("CISCO-LATITUDE-MIB", "mpExCode"),
        ("CISCO-LATITUDE-MIB", "mpSysUnit"),
        ("CISCO-LATITUDE-MIB", "mpAlarmDesc"))
)
if mibBuilder.loadTexts:
    mpMinSwAlarm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mpMinSwAlarm.setDescription("MeetingPlace Minor Software Alarm. This is generated any time MeetingPlace reports a minor hardware alarm.")


# Notifications groups

ciscoLatitudeNotifsGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 1, 2, 2)
)
ciscoLatitudeNotifsGroupRev1.setObjects(
      *(("CISCO-LATITUDE-MIB", "mpT1Down"),
        ("CISCO-LATITUDE-MIB", "mpGWSimAlarm"),
        ("CISCO-LATITUDE-MIB", "mpMajHwAlarm"),
        ("CISCO-LATITUDE-MIB", "mpMinHwAlarm"),
        ("CISCO-LATITUDE-MIB", "mpMajSwAlarm"),
        ("CISCO-LATITUDE-MIB", "mpMinSwAlarm"))
)
if mibBuilder.loadTexts:
    ciscoLatitudeNotifsGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLatitudeNotifsGroupRev1.setDescription("Notifications applicable to meetingplace.")


# Agent capabilities


# Module compliance

ciscoLatitudeMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 7185, 3, 1, 1, 1, 1)
)
ciscoLatitudeMIBComplianceRev1.setObjects(
      *(("CISCO-LATITUDE-MIB", "ciscoLatitudeAlarmGroupRev1"),
        ("CISCO-LATITUDE-MIB", "ciscoLatitudeNotifsGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoLatitudeMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLatitudeMIBComplianceRev1.setDescription("The compliance statement for entities which implement the MeetingPlace MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LATITUDE-MIB",
    **{"latitudeComm": latitudeComm,
       "latitudeReg": latitudeReg,
       "latitudeModules": latitudeModules,
       "latitudeGeneric": latitudeGeneric,
       "latitudeProducts": latitudeProducts,
       "meetingplace": meetingplace,
       "meetingplaceConfs": meetingplaceConfs,
       "ciscoLatitudeMIBCompliances": ciscoLatitudeMIBCompliances,
       "ciscoLatitudeMIBComplianceRev1": ciscoLatitudeMIBComplianceRev1,
       "ciscoLatitudeMIBGroups": ciscoLatitudeMIBGroups,
       "ciscoLatitudeAlarmGroupRev1": ciscoLatitudeAlarmGroupRev1,
       "ciscoLatitudeNotifsGroupRev1": ciscoLatitudeNotifsGroupRev1,
       "meetingplaceObjs": meetingplaceObjs,
       "meetingplaceEvents": meetingplaceEvents,
       "meetingplaceEventsV2": meetingplaceEventsV2,
       "mpT1Down": mpT1Down,
       "mpGWSimAlarm": mpGWSimAlarm,
       "mpMajHwAlarm": mpMajHwAlarm,
       "mpMinHwAlarm": mpMinHwAlarm,
       "mpMajSwAlarm": mpMajSwAlarm,
       "mpMinSwAlarm": mpMinSwAlarm,
       "mpExCode": mpExCode,
       "mpSysUnit": mpSysUnit,
       "mpHwDev": mpHwDev,
       "mpHwUnit": mpHwUnit,
       "mpHwSlot": mpHwSlot,
       "mpHwPort": mpHwPort,
       "mpAlarmDesc": mpAlarmDesc}
)
