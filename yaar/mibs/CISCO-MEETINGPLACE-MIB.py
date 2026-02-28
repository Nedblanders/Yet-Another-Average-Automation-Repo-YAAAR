# SNMP MIB module (CISCO-MEETINGPLACE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MEETINGPLACE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:49:55 2026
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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoMeetingPlaceMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 733)
)
if mibBuilder.loadTexts:
    ciscoMeetingPlaceMIB.setRevisions(
        ("2010-05-06 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoMeetingPlaceMIB.setLastUpdated("201005060000Z")
if mibBuilder.loadTexts:
    ciscoMeetingPlaceMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMeetingPlaceMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: support-meetingplace@cisco.com")
if mibBuilder.loadTexts:
    ciscoMeetingPlaceMIB.setDescription("This MIB allows management of Cisco Unified MeetingPlace (CUMP) features, CUMP is the key conferencing solution component for Cisco Unified Communications. The CUMP MIB runs on the CUMP application server and provides the status/usage information, and minor/major system alarms to the monitoring station. The monitoring station can either pull application server information through the MIB or set as a trap destination to receive alarms.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoMeetingPlaceMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoMeetingPlaceMIBNotifs = _CiscoMeetingPlaceMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 0)
)
_CiscoMeetingPlaceMIBObjects_ObjectIdentity = ObjectIdentity
ciscoMeetingPlaceMIBObjects = _CiscoMeetingPlaceMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1)
)
_CmpAlarmObjects_ObjectIdentity = ObjectIdentity
cmpAlarmObjects = _CmpAlarmObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 1)
)
_CmpExceptionCode_Type = Unsigned32
_CmpExceptionCode_Object = MibScalar
cmpExceptionCode = _CmpExceptionCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 1, 1),
    _CmpExceptionCode_Type()
)
cmpExceptionCode.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmpExceptionCode.setStatus("current")
if mibBuilder.loadTexts:
    cmpExceptionCode.setDescription("This object indicates MeetingPlace Exception Code. This is the primary code associated with each MeetingPlace exception condition. Each exception code is associated with a description, and the monitoring station will receive the cmpAlarmDesc and the exception code in the same trap. The application server will keep sending the alarm in every 1 minute until the event has been cleared.")
_CmpSysUnit_Type = Unsigned32
_CmpSysUnit_Object = MibScalar
cmpSysUnit = _CmpSysUnit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 1, 2),
    _CmpSysUnit_Type()
)
cmpSysUnit.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmpSysUnit.setStatus("current")
if mibBuilder.loadTexts:
    cmpSysUnit.setDescription("This object indicates MeetingPlace Server Unit (Component) Number. This is the unit (component) number of the server that reported the exception. In the MeetingPlace Server, there are multiple units, such as database, SIP signaling, ..., etc.")


class _CmpHwDev_Type(Integer32):
    """Custom type cmpHwDev based on Integer32"""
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


_CmpHwDev_Type.__name__ = "Integer32"
_CmpHwDev_Object = MibScalar
cmpHwDev = _CmpHwDev_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 1, 3),
    _CmpHwDev_Type()
)
cmpHwDev.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmpHwDev.setStatus("current")
if mibBuilder.loadTexts:
    cmpHwDev.setDescription("This object indicates MeetingPlace Hardware Device Code. This defines the class of device that generated a hardware fault. 'mpTemperature' - indicates the hardware temperature is high 'mpPowerSupply' - indicates the power supply failure 'mpSerialPort' - indicates the serial ports failure 'mpTapeDrive' - indicates the tape device failure 'mpHardDrive' - indicates the hard drive failure 'mpDisketteDrive' - indicates the floppy drive failure 'mpEthernet' - indicates the ethernet card failure 'mpModem' - indicates the modem failure 'mpSystemMisc' - indicates the other hardware failure 'mpDSPMSC' - indicates the DSPMSC device failure 'mpDSPPRC' - indicates the DSPPRC device failure 'mpT1Blade' - indicates the T1 line blade device failure 'mpAnalogBlade' - indicates the analog blade device failure 'mpT1Network' - indicates the T1 network device failure 'mpSystemIntegrityCard' - indicates the system integrity card failure 'mpMainMemory' - indicates the main memory failure 'mpE1Blade' - indicates the E1 blade device failure 'mpE1Network' - indicates the E1 network failure 'mpVoIPBlade' - indicates the Voice Over IP blade failure")
_CmpHwUnit_Type = Unsigned32
_CmpHwUnit_Object = MibScalar
cmpHwUnit = _CmpHwUnit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 1, 4),
    _CmpHwUnit_Type()
)
cmpHwUnit.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmpHwUnit.setStatus("current")
if mibBuilder.loadTexts:
    cmpHwUnit.setDescription("This object indicates MeetingPlace Hardware Device Unit Number. This is the unit number of the hardware device that generated a fault. For a disk this would be the SCSI ID. For a blade this would the the logical card number as defined in the system configuration.")
_CmpHwSlot_Type = Unsigned32
_CmpHwSlot_Object = MibScalar
cmpHwSlot = _CmpHwSlot_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 1, 5),
    _CmpHwSlot_Type()
)
cmpHwSlot.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmpHwSlot.setStatus("current")
if mibBuilder.loadTexts:
    cmpHwSlot.setDescription("This object indicates MeetingPlace Hardware Device Slot Number. This is the location of the hardware device that generated a fault. For a blade this would be the slot number")
_CmpHwPort_Type = Unsigned32
_CmpHwPort_Object = MibScalar
cmpHwPort = _CmpHwPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 1, 6),
    _CmpHwPort_Type()
)
cmpHwPort.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmpHwPort.setStatus("current")
if mibBuilder.loadTexts:
    cmpHwPort.setDescription("This object indicates MeetingPlace Hardware Device Port Number. This is the logical port number associated with a hardware fault. For a T1 alarm, this is the logical span number.")
_CmpAlarmDesc_Type = SnmpAdminString
_CmpAlarmDesc_Object = MibScalar
cmpAlarmDesc = _CmpAlarmDesc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 1, 7),
    _CmpAlarmDesc_Type()
)
cmpAlarmDesc.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cmpAlarmDesc.setStatus("current")
if mibBuilder.loadTexts:
    cmpAlarmDesc.setDescription("This object indicates MeetingPlace Alarm Description. This is a one-line text description of the exception condition. It comprises a string indexed by the exception code filled in with context-specific values. The exception code and alarm description has one to one mapping, the alarm description is in the admin help page.")
_CmpConferenceInfo_ObjectIdentity = ObjectIdentity
cmpConferenceInfo = _CmpConferenceInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 2)
)
_CmpPeakMeeting_Type = Unsigned32
_CmpPeakMeeting_Object = MibScalar
cmpPeakMeeting = _CmpPeakMeeting_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 2, 1),
    _CmpPeakMeeting_Type()
)
cmpPeakMeeting.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmpPeakMeeting.setStatus("current")
if mibBuilder.loadTexts:
    cmpPeakMeeting.setDescription("This object indicates the maximum number of meetings that has been scheduled during the last 24 hours time frame.")
_CmpPeakHour_Type = Unsigned32
_CmpPeakHour_Object = MibScalar
cmpPeakHour = _CmpPeakHour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 2, 2),
    _CmpPeakHour_Type()
)
cmpPeakHour.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmpPeakHour.setStatus("current")
if mibBuilder.loadTexts:
    cmpPeakHour.setDescription("This object indicates the peak hour which has the maximum number of meetings in last 24 hours. For example, if the meetingplace server has maximum number of meetings at 2pm, it will give value of 14.")
_CmpMeetingCurrent_Type = Unsigned32
_CmpMeetingCurrent_Object = MibScalar
cmpMeetingCurrent = _CmpMeetingCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 2, 3),
    _CmpMeetingCurrent_Type()
)
cmpMeetingCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmpMeetingCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cmpMeetingCurrent.setDescription("This object indicates the number of meeting on current moment at this meetingplace server.")
_CmpLicenseInfo_ObjectIdentity = ObjectIdentity
cmpLicenseInfo = _CmpLicenseInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 3)
)
_CmpAudioLicense_Type = Unsigned32
_CmpAudioLicense_Object = MibScalar
cmpAudioLicense = _CmpAudioLicense_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 3, 1),
    _CmpAudioLicense_Type()
)
cmpAudioLicense.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmpAudioLicense.setStatus("current")
if mibBuilder.loadTexts:
    cmpAudioLicense.setDescription("This object indicates the number of audio license is used on this node. .")
_CmpMaxAudioLicense_Type = Unsigned32
_CmpMaxAudioLicense_Object = MibScalar
cmpMaxAudioLicense = _CmpMaxAudioLicense_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 3, 2),
    _CmpMaxAudioLicense_Type()
)
cmpMaxAudioLicense.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmpMaxAudioLicense.setStatus("current")
if mibBuilder.loadTexts:
    cmpMaxAudioLicense.setDescription("This object indicates the maximum number of audio license that can be used on this meetingplace system.")
_CmpVideoLicense_Type = Unsigned32
_CmpVideoLicense_Object = MibScalar
cmpVideoLicense = _CmpVideoLicense_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 3, 3),
    _CmpVideoLicense_Type()
)
cmpVideoLicense.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmpVideoLicense.setStatus("current")
if mibBuilder.loadTexts:
    cmpVideoLicense.setDescription("This object indicates the number of video license is used on this node.")
_CmpMaxVideoLicense_Type = Unsigned32
_CmpMaxVideoLicense_Object = MibScalar
cmpMaxVideoLicense = _CmpMaxVideoLicense_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 3, 4),
    _CmpMaxVideoLicense_Type()
)
cmpMaxVideoLicense.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmpMaxVideoLicense.setStatus("current")
if mibBuilder.loadTexts:
    cmpMaxVideoLicense.setDescription("This object indicates the maximum number of video license that can be used on this meetingplace system.")
_CmpUsageInfo_ObjectIdentity = ObjectIdentity
cmpUsageInfo = _CmpUsageInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 4)
)
_CmpVideoPortsUsage_Type = Unsigned32
_CmpVideoPortsUsage_Object = MibScalar
cmpVideoPortsUsage = _CmpVideoPortsUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 4, 1),
    _CmpVideoPortsUsage_Type()
)
cmpVideoPortsUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmpVideoPortsUsage.setStatus("current")
if mibBuilder.loadTexts:
    cmpVideoPortsUsage.setDescription("This object indicates the number of video ports in use at this meetingplace server on the current moment.")
_CmpMaxVideoPortsAvailable_Type = Unsigned32
_CmpMaxVideoPortsAvailable_Object = MibScalar
cmpMaxVideoPortsAvailable = _CmpMaxVideoPortsAvailable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 4, 2),
    _CmpMaxVideoPortsAvailable_Type()
)
cmpMaxVideoPortsAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmpMaxVideoPortsAvailable.setStatus("current")
if mibBuilder.loadTexts:
    cmpMaxVideoPortsAvailable.setDescription("This object indicates the maximum number of video ports available on this meetingplace server.")
_CmpAudioPortsUsage_Type = Unsigned32
_CmpAudioPortsUsage_Object = MibScalar
cmpAudioPortsUsage = _CmpAudioPortsUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 4, 3),
    _CmpAudioPortsUsage_Type()
)
cmpAudioPortsUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmpAudioPortsUsage.setStatus("current")
if mibBuilder.loadTexts:
    cmpAudioPortsUsage.setDescription("This object indicates the number of audio ports in use at this meetingplace server on the current moment.")
_CmpMaxAudioPortsAvailable_Type = Unsigned32
_CmpMaxAudioPortsAvailable_Object = MibScalar
cmpMaxAudioPortsAvailable = _CmpMaxAudioPortsAvailable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 4, 4),
    _CmpMaxAudioPortsAvailable_Type()
)
cmpMaxAudioPortsAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmpMaxAudioPortsAvailable.setStatus("current")
if mibBuilder.loadTexts:
    cmpMaxAudioPortsAvailable.setDescription("This object indicates the maximum number of audio ports available on this meetingplace server.")
_CmpMaxAudioPortsUsage24Hours_Type = Unsigned32
_CmpMaxAudioPortsUsage24Hours_Object = MibScalar
cmpMaxAudioPortsUsage24Hours = _CmpMaxAudioPortsUsage24Hours_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 4, 5),
    _CmpMaxAudioPortsUsage24Hours_Type()
)
cmpMaxAudioPortsUsage24Hours.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmpMaxAudioPortsUsage24Hours.setStatus("current")
if mibBuilder.loadTexts:
    cmpMaxAudioPortsUsage24Hours.setDescription("This object indicates the maximum number of audio ports has been used during the last 24 hours.")
_CmpMaxVideoPortsUsage24Hours_Type = Unsigned32
_CmpMaxVideoPortsUsage24Hours_Object = MibScalar
cmpMaxVideoPortsUsage24Hours = _CmpMaxVideoPortsUsage24Hours_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 4, 6),
    _CmpMaxVideoPortsUsage24Hours_Type()
)
cmpMaxVideoPortsUsage24Hours.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmpMaxVideoPortsUsage24Hours.setStatus("current")
if mibBuilder.loadTexts:
    cmpMaxVideoPortsUsage24Hours.setDescription("This object indicates the maximum number of video ports has been used during the last 24 hours.")
_CmpNodeInfo_ObjectIdentity = ObjectIdentity
cmpNodeInfo = _CmpNodeInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 5)
)
_CmpNodeDeployType_Type = OctetString
_CmpNodeDeployType_Object = MibScalar
cmpNodeDeployType = _CmpNodeDeployType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 5, 1),
    _CmpNodeDeployType_Type()
)
cmpNodeDeployType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmpNodeDeployType.setStatus("current")
if mibBuilder.loadTexts:
    cmpNodeDeployType.setDescription("This object indicates the meetingplace deployment type. It can be webex type I, webex type II and audio only.")
_CmpNodeRole_Type = OctetString
_CmpNodeRole_Object = MibScalar
cmpNodeRole = _CmpNodeRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 5, 2),
    _CmpNodeRole_Type()
)
cmpNodeRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmpNodeRole.setStatus("current")
if mibBuilder.loadTexts:
    cmpNodeRole.setDescription("This object indicates the role of this MeetingPlace node, this meetingplace node can be acting as a master node, leaf node, replica node, or TSPP node.")
_CmpRegionInfo_Type = OctetString
_CmpRegionInfo_Object = MibScalar
cmpRegionInfo = _CmpRegionInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 5, 3),
    _CmpRegionInfo_Type()
)
cmpRegionInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmpRegionInfo.setStatus("current")
if mibBuilder.loadTexts:
    cmpRegionInfo.setDescription("This object indicates which geographic region the meetingplace server is located.")
_CmpSiteInfo_Type = OctetString
_CmpSiteInfo_Object = MibScalar
cmpSiteInfo = _CmpSiteInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 5, 4),
    _CmpSiteInfo_Type()
)
cmpSiteInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmpSiteInfo.setStatus("current")
if mibBuilder.loadTexts:
    cmpSiteInfo.setDescription("This object indicates which geographic site the meetingplace server is located.")
_CmpNotificationStatus_Type = TruthValue
_CmpNotificationStatus_Object = MibScalar
cmpNotificationStatus = _CmpNotificationStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 1, 6),
    _CmpNotificationStatus_Type()
)
cmpNotificationStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmpNotificationStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmpNotificationStatus.setDescription("This object specifies the current status of the notification. The notifications are generated when the object is set to 'true'. The notifications, which are controlled by this MIB object, include the cmpT1Down, cmpGWSimAlarm, cmpMajHwAlarm, cmpMinHwAlarm, cmpMajSwAlarm, and cmpMinSwAlarm.")
_CiscoMeetingPlaceMIBConform_ObjectIdentity = ObjectIdentity
ciscoMeetingPlaceMIBConform = _CiscoMeetingPlaceMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 2)
)
_CmpMIBCompliances_ObjectIdentity = ObjectIdentity
cmpMIBCompliances = _CmpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 2, 1)
)
_CmpMIBGroups_ObjectIdentity = ObjectIdentity
cmpMIBGroups = _CmpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 2, 2)
)

# Managed Objects groups

cmpAlarmGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 2, 2, 1)
)
cmpAlarmGroup.setObjects(
      *(("CISCO-MEETINGPLACE-MIB", "cmpExceptionCode"),
        ("CISCO-MEETINGPLACE-MIB", "cmpSysUnit"),
        ("CISCO-MEETINGPLACE-MIB", "cmpHwDev"),
        ("CISCO-MEETINGPLACE-MIB", "cmpHwUnit"),
        ("CISCO-MEETINGPLACE-MIB", "cmpHwSlot"),
        ("CISCO-MEETINGPLACE-MIB", "cmpHwPort"),
        ("CISCO-MEETINGPLACE-MIB", "cmpAlarmDesc"),
        ("CISCO-MEETINGPLACE-MIB", "cmpNotificationStatus"))
)
if mibBuilder.loadTexts:
    cmpAlarmGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmpAlarmGroup.setDescription("A collection of objects representing alarms within MeetingPlace.")

cmpInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 2, 2, 3)
)
cmpInfoGroup.setObjects(
      *(("CISCO-MEETINGPLACE-MIB", "cmpPeakMeeting"),
        ("CISCO-MEETINGPLACE-MIB", "cmpPeakHour"),
        ("CISCO-MEETINGPLACE-MIB", "cmpMaxAudioPortsUsage24Hours"),
        ("CISCO-MEETINGPLACE-MIB", "cmpAudioLicense"),
        ("CISCO-MEETINGPLACE-MIB", "cmpMaxAudioLicense"),
        ("CISCO-MEETINGPLACE-MIB", "cmpVideoLicense"),
        ("CISCO-MEETINGPLACE-MIB", "cmpMaxVideoLicense"),
        ("CISCO-MEETINGPLACE-MIB", "cmpVideoPortsUsage"),
        ("CISCO-MEETINGPLACE-MIB", "cmpMaxVideoPortsAvailable"),
        ("CISCO-MEETINGPLACE-MIB", "cmpAudioPortsUsage"),
        ("CISCO-MEETINGPLACE-MIB", "cmpMaxAudioPortsAvailable"),
        ("CISCO-MEETINGPLACE-MIB", "cmpMeetingCurrent"),
        ("CISCO-MEETINGPLACE-MIB", "cmpMaxVideoPortsUsage24Hours"),
        ("CISCO-MEETINGPLACE-MIB", "cmpNodeDeployType"),
        ("CISCO-MEETINGPLACE-MIB", "cmpNodeRole"),
        ("CISCO-MEETINGPLACE-MIB", "cmpRegionInfo"),
        ("CISCO-MEETINGPLACE-MIB", "cmpSiteInfo"))
)
if mibBuilder.loadTexts:
    cmpInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmpInfoGroup.setDescription("A collection of objects representing the MeetingPlace application server status information.")


# Notification objects

cmpT1Down = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 0, 1)
)
if mibBuilder.loadTexts:
    cmpT1Down.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmpT1Down.setDescription("MeetingPlace T1 line Down Alarm. This notification indicates that there is a problem with a telephony port which is caused when the T1 line goes down.")

cmpGWSimAlarm = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 0, 2)
)
if mibBuilder.loadTexts:
    cmpGWSimAlarm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmpGWSimAlarm.setDescription("MeetingPlace Gateway Alarm. This notification indicates an alarm generated by a MeetingPlace gateway system, when the gateway system is blocking the signaling.")

cmpMajHwAlarm = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 0, 3)
)
cmpMajHwAlarm.setObjects(
      *(("CISCO-MEETINGPLACE-MIB", "cmpExceptionCode"),
        ("CISCO-MEETINGPLACE-MIB", "cmpSysUnit"),
        ("CISCO-MEETINGPLACE-MIB", "cmpHwDev"),
        ("CISCO-MEETINGPLACE-MIB", "cmpHwUnit"),
        ("CISCO-MEETINGPLACE-MIB", "cmpHwSlot"),
        ("CISCO-MEETINGPLACE-MIB", "cmpHwPort"))
)
if mibBuilder.loadTexts:
    cmpMajHwAlarm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmpMajHwAlarm.setDescription("MeetingPlace Major Hardware Alarm. The network management station will receive the trap, and see the description in cmpAlarmDesc. The system will keep sending alarms until alarms have been cleared. This notification indicates any major hardware alarms reported in the system. cmpExCode is MeetingPlace Exception Code cmpSysUnit is MeetingPlace Server Unit Number cmpHwDev is MeetingPlace Hardware Device Code cmpHwUnit is MeetingPlace Hardware Device Unit Number cmpHwSlot is MeetingPlace Hardware Device Slot Number cmpHwPort is MeetingPlace Hardware Device Port Number")

cmpMinHwAlarm = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 0, 4)
)
cmpMinHwAlarm.setObjects(
      *(("CISCO-MEETINGPLACE-MIB", "cmpExceptionCode"),
        ("CISCO-MEETINGPLACE-MIB", "cmpSysUnit"),
        ("CISCO-MEETINGPLACE-MIB", "cmpHwDev"),
        ("CISCO-MEETINGPLACE-MIB", "cmpHwUnit"),
        ("CISCO-MEETINGPLACE-MIB", "cmpHwSlot"),
        ("CISCO-MEETINGPLACE-MIB", "cmpHwPort"))
)
if mibBuilder.loadTexts:
    cmpMinHwAlarm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmpMinHwAlarm.setDescription("MeetingPlace Minor Hardware Alarm. This notification indicates any major hardware alarms reported in the system. The network management station will receive the trap, and see the description in cmpAlarmDesc. The system will keep sending alarms until alarms have been cleared. cmpExCode is MeetingPlace Exception Code cmpSysUnit is MeetingPlace Server Unit Number cmpHwDev is MeetingPlace Hardware Device Code cmpHwUnit is MeetingPlace Hardware Device Unit Number cmpHwSlot is MeetingPlace Hardware Device Slot Number cmpHwPort is MeetingPlace Hardware Device Port Number")

cmpMajSwAlarm = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 0, 5)
)
cmpMajSwAlarm.setObjects(
      *(("CISCO-MEETINGPLACE-MIB", "cmpExceptionCode"),
        ("CISCO-MEETINGPLACE-MIB", "cmpSysUnit"),
        ("CISCO-MEETINGPLACE-MIB", "cmpAlarmDesc"))
)
if mibBuilder.loadTexts:
    cmpMajSwAlarm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmpMajSwAlarm.setDescription("MeetingPlace Major Software Alarm. This notification indicates any major software alarms reported in the system. The network management station will receive the trap, and see the description in cmpAlarmDesc. The system will keep sending alarms until alarms have been cleared. cmpExCode is MeetingPlace Exception Code cmpSysUnit is MeetingPlace Server Unit Number cmpAlarmDesc is MeetingPlace Alarm Description")

cmpMinSwAlarm = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 0, 6)
)
cmpMinSwAlarm.setObjects(
      *(("CISCO-MEETINGPLACE-MIB", "cmpExceptionCode"),
        ("CISCO-MEETINGPLACE-MIB", "cmpSysUnit"),
        ("CISCO-MEETINGPLACE-MIB", "cmpAlarmDesc"))
)
if mibBuilder.loadTexts:
    cmpMinSwAlarm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmpMinSwAlarm.setDescription("MeetingPlace Minor Software Alarm. This notification indicates any minor software alarms reported in the system. The network management station will receive the trap, and see the description in cmpAlarmDesc. The system will keep sending alarms until alarms have been cleared. cmpExCode is MeetingPlace Exception Code cmpSysUnit is the MeetingPlace Server Unit Number cmpAlarmDesc is MeetingPlace Alarm Description")


# Notifications groups

cmpNotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 2, 2, 2)
)
cmpNotifsGroup.setObjects(
      *(("CISCO-MEETINGPLACE-MIB", "cmpT1Down"),
        ("CISCO-MEETINGPLACE-MIB", "cmpGWSimAlarm"),
        ("CISCO-MEETINGPLACE-MIB", "cmpMajHwAlarm"),
        ("CISCO-MEETINGPLACE-MIB", "cmpMinHwAlarm"),
        ("CISCO-MEETINGPLACE-MIB", "cmpMajSwAlarm"),
        ("CISCO-MEETINGPLACE-MIB", "cmpMinSwAlarm"))
)
if mibBuilder.loadTexts:
    cmpNotifsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmpNotifsGroup.setDescription("The notifications generated by this MIB module.")


# Agent capabilities


# Module compliance

cmpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 733, 2, 1, 1)
)
cmpMIBCompliance.setObjects(
      *(("CISCO-MEETINGPLACE-MIB", "cmpAlarmGroup"),
        ("CISCO-MEETINGPLACE-MIB", "cmpNotifsGroup"),
        ("CISCO-MEETINGPLACE-MIB", "cmpInfoGroup"))
)
if mibBuilder.loadTexts:
    cmpMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmpMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco MeetingPlace MIB for MeetingPlace.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MEETINGPLACE-MIB",
    **{"ciscoMeetingPlaceMIB": ciscoMeetingPlaceMIB,
       "ciscoMeetingPlaceMIBNotifs": ciscoMeetingPlaceMIBNotifs,
       "cmpT1Down": cmpT1Down,
       "cmpGWSimAlarm": cmpGWSimAlarm,
       "cmpMajHwAlarm": cmpMajHwAlarm,
       "cmpMinHwAlarm": cmpMinHwAlarm,
       "cmpMajSwAlarm": cmpMajSwAlarm,
       "cmpMinSwAlarm": cmpMinSwAlarm,
       "ciscoMeetingPlaceMIBObjects": ciscoMeetingPlaceMIBObjects,
       "cmpAlarmObjects": cmpAlarmObjects,
       "cmpExceptionCode": cmpExceptionCode,
       "cmpSysUnit": cmpSysUnit,
       "cmpHwDev": cmpHwDev,
       "cmpHwUnit": cmpHwUnit,
       "cmpHwSlot": cmpHwSlot,
       "cmpHwPort": cmpHwPort,
       "cmpAlarmDesc": cmpAlarmDesc,
       "cmpConferenceInfo": cmpConferenceInfo,
       "cmpPeakMeeting": cmpPeakMeeting,
       "cmpPeakHour": cmpPeakHour,
       "cmpMeetingCurrent": cmpMeetingCurrent,
       "cmpLicenseInfo": cmpLicenseInfo,
       "cmpAudioLicense": cmpAudioLicense,
       "cmpMaxAudioLicense": cmpMaxAudioLicense,
       "cmpVideoLicense": cmpVideoLicense,
       "cmpMaxVideoLicense": cmpMaxVideoLicense,
       "cmpUsageInfo": cmpUsageInfo,
       "cmpVideoPortsUsage": cmpVideoPortsUsage,
       "cmpMaxVideoPortsAvailable": cmpMaxVideoPortsAvailable,
       "cmpAudioPortsUsage": cmpAudioPortsUsage,
       "cmpMaxAudioPortsAvailable": cmpMaxAudioPortsAvailable,
       "cmpMaxAudioPortsUsage24Hours": cmpMaxAudioPortsUsage24Hours,
       "cmpMaxVideoPortsUsage24Hours": cmpMaxVideoPortsUsage24Hours,
       "cmpNodeInfo": cmpNodeInfo,
       "cmpNodeDeployType": cmpNodeDeployType,
       "cmpNodeRole": cmpNodeRole,
       "cmpRegionInfo": cmpRegionInfo,
       "cmpSiteInfo": cmpSiteInfo,
       "cmpNotificationStatus": cmpNotificationStatus,
       "ciscoMeetingPlaceMIBConform": ciscoMeetingPlaceMIBConform,
       "cmpMIBCompliances": cmpMIBCompliances,
       "cmpMIBCompliance": cmpMIBCompliance,
       "cmpMIBGroups": cmpMIBGroups,
       "cmpAlarmGroup": cmpAlarmGroup,
       "cmpNotifsGroup": cmpNotifsGroup,
       "cmpInfoGroup": cmpInfoGroup}
)
