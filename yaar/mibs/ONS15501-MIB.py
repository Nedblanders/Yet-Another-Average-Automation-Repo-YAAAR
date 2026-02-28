# SNMP MIB module (ONS15501-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ONS15501-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:36:21 2026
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

(PhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "PhysicalIndex")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention,
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ons15501MIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11)
)
if mibBuilder.loadTexts:
    ons15501MIB.setRevisions(
        ("2002-08-29 16:00",
         "2002-03-18 12:30")
    )
if mibBuilder.loadTexts:
    ons15501MIB.setLastUpdated("200208291600Z")
if mibBuilder.loadTexts:
    ons15501MIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ons15501MIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-dwdm@cisco.com")
if mibBuilder.loadTexts:
    ons15501MIB.setDescription("The MIB definitions for ONS-15501 Optical Amplifier.")


# Types definitions


# TEXTUAL-CONVENTIONS



class Ons15501ImageDnLoadStatus(TextualConvention, Integer32):
    status = "current"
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
              15)
        )
    )
    namedValues = NamedValues(
        *(("notInitiated", 1),
          ("inProgress", 2),
          ("failedUnknownErr", 3),
          ("failedFileNotFound", 4),
          ("failedAccessDenied", 5),
          ("failedTimedOut", 6),
          ("completedSuccessfully", 7),
          ("failedInDownload", 8),
          ("failedTimeoutInDownload", 9),
          ("failedToConnectToServer", 10),
          ("failedWhileWritingToFlash", 11),
          ("failedIllegalOperation", 12),
          ("failedFileExists", 13),
          ("failedUnknownTransferId", 14),
          ("failedUnknownUser", 15))
    )

    if mibBuilder.loadTexts:
        description = "The operational states for software image download. This enumerates all possible failure conditions."


class Ons15501AdminStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 1),
          ("enabled", 2))
    )

    if mibBuilder.loadTexts:
        description = "The Administrative state for a configured object."


class Ons15501NTPStatus(TextualConvention, Integer32):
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
        *(("disabled", 1),
          ("bothServersBad", 2),
          ("usingPrimary", 3),
          ("usingSecondary", 4),
          ("unknown", 5))
    )

    if mibBuilder.loadTexts:
        description = "The operational state for NTP client. It may be 'unknown' if the NTP client has just started."


class Ons15501TenthVolt(TextualConvention, Integer32):
    status = "current"
    displayHint = "d-1"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1000, 0),
    )

    if mibBuilder.loadTexts:
        description = "This data type represents voltage levels that are normally expressed in volts. Units are in tenths of a volt; for example, -48.1 volts will be represented as -481."


class Ons15501TenthdB(TextualConvention, Integer32):
    status = "current"
    displayHint = "d-1"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1000, 500),
    )

    if mibBuilder.loadTexts:
        description = "This data type represents power levels (or power gain) that are normally expressed in dBm (dB). Units are in tenths of a dBm (db); for example, -5.1 dB will be represented as -51"


class Ons15501TenthCentigrade(TextualConvention, Integer32):
    status = "current"
    displayHint = "d-1"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-500, 1000),
    )

    if mibBuilder.loadTexts:
        description = "This data type represents temperature values that are normally expressed in Centigrade. Units are in tenths of a Centigrade; for example, -5.1 Centigrade will be represented as -51."


class Ons15501AlarmStatus(TextualConvention, Integer32):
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
        *(("critical", 1),
          ("major", 2),
          ("minor", 3),
          ("info", 4),
          ("noAlarm", 5))
    )

    if mibBuilder.loadTexts:
        description = "Represents a alarm level"


class Ons15501TrapTypeEnumeration(TextualConvention, Integer32):
    status = "current"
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
              32767)
        )
    )
    namedValues = NamedValues(
        *(("unacceptableAmbientTemperature", 1),
          ("unacceptableElectricalPower", 2),
          ("inputSignalPowerTooLow", 3),
          ("unacceptableOutputSignalPower", 4),
          ("embeddedControllerCommFailure", 5),
          ("softwareUpgradeInitiated", 6),
          ("softwareUpgradeFailed", 7),
          ("softwareUpgradeCompleted", 8),
          ("softwareRebootInitiated", 9),
          ("softwareRolledBack", 10),
          ("configurationChanged", 11),
          ("unacceptableGain", 12),
          ("laserPumpBad", 13),
          ("eEPROMBad", 14),
          ("unknown", 32767))
    )

    if mibBuilder.loadTexts:
        description = "This provides the details on type of alarm none - No exception unacceptableAmbientTemperature, - the temperature measured by thermal sensor shows value outside the operational limits. unacceptableElectricalPower, - the measured power supply level(s) are not within range. inputSignalPowerTooLow, - the measured input signal power is not within range. unacceptableOutputSignalPower, - the measured output signal power is not within range. embeddedControllerCommFailure, - the communication with embedded controller has failed. softwareUpgradeInitiated, - a TFTP/FTP request has been launched softwareUpgradeFailed, - a TFTP/FTP request that was launched has failed softwareUpgradeCompleted, - a TFTP/FTP request that was launched has completed softwareRebootInitiated, - a reboot has been requested on the unit softwareRolledBack, - the unit has booted from a bank that is not the programmed bank. This is possibly because the image from programmed bank was bad or because the boot loader was explicitly asked to boot from another bank (using the console). configurationChanged, - a writeable attribute has been modified (through any of the management interface exposed by the system - e.g. CLI. SNMP etc.) unacceptableGain, - equipment is unable to achieve the planned level for gain. laserPumpBad, - the measured parameters for the laser show that a laser pump has gone bad. eEPROMBad, - the writes / reads from EEPROM have problems. "


class Ons15501TrapDirectionEnumeration(TextualConvention, Integer32):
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
        *(("dontCare", 1),
          ("asserted", 2),
          ("cleared", 3))
    )

    if mibBuilder.loadTexts:
        description = "Represents a alarm level"


# MIB Managed Objects in the order of their OIDs

_Synchronous_ObjectIdentity = ObjectIdentity
synchronous = _Synchronous_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 1869)
)
_SynEmbLx_ObjectIdentity = ObjectIdentity
synEmbLx = _SynEmbLx_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 11)
)
_Ons15501Sys_ObjectIdentity = ObjectIdentity
ons15501Sys = _Ons15501Sys_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1)
)
_Ons15501SysDevFlash1Image_Type = DisplayString
_Ons15501SysDevFlash1Image_Object = MibScalar
ons15501SysDevFlash1Image = _Ons15501SysDevFlash1Image_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 1),
    _Ons15501SysDevFlash1Image_Type()
)
ons15501SysDevFlash1Image.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501SysDevFlash1Image.setStatus("current")
if mibBuilder.loadTexts:
    ons15501SysDevFlash1Image.setDescription("Gives the name of the software programmed on flash bank one.")
_Ons15501SysDevFlash2Image_Type = DisplayString
_Ons15501SysDevFlash2Image_Object = MibScalar
ons15501SysDevFlash2Image = _Ons15501SysDevFlash2Image_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 2),
    _Ons15501SysDevFlash2Image_Type()
)
ons15501SysDevFlash2Image.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501SysDevFlash2Image.setStatus("current")
if mibBuilder.loadTexts:
    ons15501SysDevFlash2Image.setDescription("Gives the name of the software programmed on flash bank two.")
_Ons15501SysDevFlash3Image_Type = DisplayString
_Ons15501SysDevFlash3Image_Object = MibScalar
ons15501SysDevFlash3Image = _Ons15501SysDevFlash3Image_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 3),
    _Ons15501SysDevFlash3Image_Type()
)
ons15501SysDevFlash3Image.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501SysDevFlash3Image.setStatus("current")
if mibBuilder.loadTexts:
    ons15501SysDevFlash3Image.setDescription("Gives the name of the software programmed on flash bank three.")
_Ons15501SysSwDownload_Type = DisplayString
_Ons15501SysSwDownload_Object = MibScalar
ons15501SysSwDownload = _Ons15501SysSwDownload_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 4),
    _Ons15501SysSwDownload_Type()
)
ons15501SysSwDownload.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ons15501SysSwDownload.setStatus("current")
if mibBuilder.loadTexts:
    ons15501SysSwDownload.setDescription("Used to control the image download to the flash banks. NOTE: Read on this attribute returns the last t/ftp command, without login/password. For s/w release 4.0 and above, the value read back includes the Kilo-Bytes downloaded for last download command. It is the size of file downloaded (in KB), if the download has completed. If a download is in progress this value would correspond to Kilo-Bytes successfully downloaded so far. For set the string syntax is one of the following a. abort - Aborts the current download b. ftp:<svr-IP>:<login>:<pass>:<path>:<fName>:<flash#>[:passive] - Download image using ftp c. tftp:<srvr-IP>:<fName>:<flashNo> - Download image using tftp where <svr-IP> - is t/ftp server name <login> - is login to be used for ftp (default anonymous) <pass> - password for the login name for ftp (default - no passwd - passwd is empty string) <path> - path to be given on ftp prompt for cd (default - skip cd command ) <fName> - name of the file to be downloaded and burnt to the flash - NO DEFAULTS - because the filename is used as distinguishing versions there are no defaults for this command. For TFTP Path information is part of the filename <flash#> - which flash has to be burnt [1|2|3] NOTE: Burn to active bank fails passive - if `passive` is specified, ftp is done using passive mode (provided for FTP download across firewall). NOTE: None of the fields should contain ':' within them, as it is used as field separator.")


class _Ons15501SysDevActiveImage_Type(Unsigned32):
    """Custom type ons15501SysDevActiveImage based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 3),
    )


_Ons15501SysDevActiveImage_Type.__name__ = "Unsigned32"
_Ons15501SysDevActiveImage_Object = MibScalar
ons15501SysDevActiveImage = _Ons15501SysDevActiveImage_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 5),
    _Ons15501SysDevActiveImage_Type()
)
ons15501SysDevActiveImage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501SysDevActiveImage.setStatus("current")
if mibBuilder.loadTexts:
    ons15501SysDevActiveImage.setDescription("Show currently active image's bank number. This may be different from ons15501SysConfiguredActiveImage, if a. The image on ons15501SysConfiguredActiveImage did not boot properly. b. User chose another bank during bootup, using the serial console port. ")
_Ons15501SysDeviceManagerList_Type = DisplayString
_Ons15501SysDeviceManagerList_Object = MibScalar
ons15501SysDeviceManagerList = _Ons15501SysDeviceManagerList_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 6),
    _Ons15501SysDeviceManagerList_Type()
)
ons15501SysDeviceManagerList.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501SysDeviceManagerList.setStatus("current")
if mibBuilder.loadTexts:
    ons15501SysDeviceManagerList.setDescription("A ',' separated list of managers that will receive the Traps. If a specific host should receive the traps sent from this unit, it should be added to the list using CLI. Up to 16 managers can be present in this list.")
_Ons15501SysSwDownloadStatus_Type = Ons15501ImageDnLoadStatus
_Ons15501SysSwDownloadStatus_Object = MibScalar
ons15501SysSwDownloadStatus = _Ons15501SysSwDownloadStatus_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 7),
    _Ons15501SysSwDownloadStatus_Type()
)
ons15501SysSwDownloadStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501SysSwDownloadStatus.setStatus("current")
if mibBuilder.loadTexts:
    ons15501SysSwDownloadStatus.setDescription("Denotes the FTP/TFTP status. Please refer to the description of Ons15501ImageDnLoadStatus for a list of supported values")


class _Ons15501SysConfiguredImage_Type(Unsigned32):
    """Custom type ons15501SysConfiguredImage based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 3),
    )


_Ons15501SysConfiguredImage_Type.__name__ = "Unsigned32"
_Ons15501SysConfiguredImage_Object = MibScalar
ons15501SysConfiguredImage = _Ons15501SysConfiguredImage_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 8),
    _Ons15501SysConfiguredImage_Type()
)
ons15501SysConfiguredImage.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ons15501SysConfiguredImage.setStatus("current")
if mibBuilder.loadTexts:
    ons15501SysConfiguredImage.setDescription("Set/Show configured value for flash-bank number to be used on reboot. A set on this attribute will result in a reboot of the system. To restart the system, write back the same value as the one read from it (or from ons15501SysDevActiveImage).")
_Ons15501CLEICode_Type = DisplayString
_Ons15501CLEICode_Object = MibScalar
ons15501CLEICode = _Ons15501CLEICode_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 9),
    _Ons15501CLEICode_Type()
)
ons15501CLEICode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501CLEICode.setStatus("current")
if mibBuilder.loadTexts:
    ons15501CLEICode.setReference("Bellcore Technical Reference GR-485-CORE, COMMON LANGUAGE Equipment Processes and Guidelines, Issue 2, October, 1995.")
if mibBuilder.loadTexts:
    ons15501CLEICode.setDescription("This attribute represents the CLEI (Common Language Equipment Identifier) code for the ONS15501.")
_Ons15501PrimaryNTP_Type = IpAddress
_Ons15501PrimaryNTP_Object = MibScalar
ons15501PrimaryNTP = _Ons15501PrimaryNTP_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 10),
    _Ons15501PrimaryNTP_Type()
)
ons15501PrimaryNTP.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ons15501PrimaryNTP.setStatus("current")
if mibBuilder.loadTexts:
    ons15501PrimaryNTP.setDescription("The IP address for the primary NTP server.")
_Ons15501SecondaryNTP_Type = IpAddress
_Ons15501SecondaryNTP_Object = MibScalar
ons15501SecondaryNTP = _Ons15501SecondaryNTP_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 11),
    _Ons15501SecondaryNTP_Type()
)
ons15501SecondaryNTP.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ons15501SecondaryNTP.setStatus("current")
if mibBuilder.loadTexts:
    ons15501SecondaryNTP.setDescription("The IP address for the secondary NTP server.")
_Ons15501NTPAdminStatus_Type = Ons15501AdminStatus
_Ons15501NTPAdminStatus_Object = MibScalar
ons15501NTPAdminStatus = _Ons15501NTPAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 12),
    _Ons15501NTPAdminStatus_Type()
)
ons15501NTPAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ons15501NTPAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    ons15501NTPAdminStatus.setDescription("The configured administrative status for NTP.")
_Ons15501NTPOperationalStatus_Type = Ons15501NTPStatus
_Ons15501NTPOperationalStatus_Object = MibScalar
ons15501NTPOperationalStatus = _Ons15501NTPOperationalStatus_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 13),
    _Ons15501NTPOperationalStatus_Type()
)
ons15501NTPOperationalStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501NTPOperationalStatus.setStatus("current")
if mibBuilder.loadTexts:
    ons15501NTPOperationalStatus.setDescription("The operational status for NTP.")
_Ons15501ActiveSoftwareVer_Type = DisplayString
_Ons15501ActiveSoftwareVer_Object = MibScalar
ons15501ActiveSoftwareVer = _Ons15501ActiveSoftwareVer_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 14),
    _Ons15501ActiveSoftwareVer_Type()
)
ons15501ActiveSoftwareVer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501ActiveSoftwareVer.setStatus("current")
if mibBuilder.loadTexts:
    ons15501ActiveSoftwareVer.setDescription("This attribute provides the active software version. This will be same as the entPhysicalSoftwareRev for the entry corresponding to the chassis.")
_Ons15501LastConfigChangeTime_Type = TimeStamp
_Ons15501LastConfigChangeTime_Object = MibScalar
ons15501LastConfigChangeTime = _Ons15501LastConfigChangeTime_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 15),
    _Ons15501LastConfigChangeTime_Type()
)
ons15501LastConfigChangeTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501LastConfigChangeTime.setStatus("current")
if mibBuilder.loadTexts:
    ons15501LastConfigChangeTime.setDescription("The value of sysUpTime when last configuration change was done. NMS may use this information to synchronize if some configuration has changed on the unit.")
_Ons15501InRemoteInfoUpdateTime_Type = TimeStamp
_Ons15501InRemoteInfoUpdateTime_Object = MibScalar
ons15501InRemoteInfoUpdateTime = _Ons15501InRemoteInfoUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 16),
    _Ons15501InRemoteInfoUpdateTime_Type()
)
ons15501InRemoteInfoUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501InRemoteInfoUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    ons15501InRemoteInfoUpdateTime.setDescription("This attribute gives the time-stamp when one or more of ons15501InRemoteChassisName, ons15501InRemotePortName, or ons15501InRemoteAgentIpAddr was changed. NMS may use this information to find the latest information if data from remote unit does not match that of this unit.")
_Ons15501InRemoteChassisName_Type = DisplayString
_Ons15501InRemoteChassisName_Object = MibScalar
ons15501InRemoteChassisName = _Ons15501InRemoteChassisName_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 17),
    _Ons15501InRemoteChassisName_Type()
)
ons15501InRemoteChassisName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ons15501InRemoteChassisName.setStatus("current")
if mibBuilder.loadTexts:
    ons15501InRemoteChassisName.setDescription("Manager initialized string value to identify the chassis associated with remote connection for optical input. ons15501InRemoteChassisName would be a ZERO length string if the input link is disabled. To disable the input link details set ons15501InRemoteChassisName to ZERO length string and ons15501InRemoteAgentIpAddr to 0.0.0.0.")
_Ons15501InRemotePortName_Type = DisplayString
_Ons15501InRemotePortName_Object = MibScalar
ons15501InRemotePortName = _Ons15501InRemotePortName_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 18),
    _Ons15501InRemotePortName_Type()
)
ons15501InRemotePortName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ons15501InRemotePortName.setStatus("current")
if mibBuilder.loadTexts:
    ons15501InRemotePortName.setDescription("Manager initialized string value to identify the the port (on remote chassis) associated with remote connection for optical input. ons15501InRemotePortName would be a ZERO length string if the input link is disabled. To disable the input link details set ons15501InRemoteChassisName to ZERO length string and ons15501InRemoteAgentIpAddr to 0.0.0.0.")
_Ons15501InRemoteAgentIpAddr_Type = IpAddress
_Ons15501InRemoteAgentIpAddr_Object = MibScalar
ons15501InRemoteAgentIpAddr = _Ons15501InRemoteAgentIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 19),
    _Ons15501InRemoteAgentIpAddr_Type()
)
ons15501InRemoteAgentIpAddr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ons15501InRemoteAgentIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    ons15501InRemoteAgentIpAddr.setDescription("Manager initialized string value to identify the network address to be used to reach the SNMP agent entity containing information about the port and chassis providing optical input. ons15501InRemoteAgentIpAddr would be a 0.0.0.0 if the input link is disabled. To disable the input link entry set ons15501InRemoteChassisName to ZERO length string and ons15501InRemoteAgentIpAddr to 0.0.0.0.")
_Ons15501OutRemoteInfoUpdateTime_Type = TimeStamp
_Ons15501OutRemoteInfoUpdateTime_Object = MibScalar
ons15501OutRemoteInfoUpdateTime = _Ons15501OutRemoteInfoUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 20),
    _Ons15501OutRemoteInfoUpdateTime_Type()
)
ons15501OutRemoteInfoUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501OutRemoteInfoUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    ons15501OutRemoteInfoUpdateTime.setDescription("This attribute gives the time-stamp when one or more of ons15501OutRemoteChassisName, ons15501OutRemotePortName, or ons15501OutRemoteAgentIpAddr was changed. NMS may use this information to find the latest information if data from remote unit does not match that of this unit.")
_Ons15501OutRemoteChassisName_Type = DisplayString
_Ons15501OutRemoteChassisName_Object = MibScalar
ons15501OutRemoteChassisName = _Ons15501OutRemoteChassisName_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 21),
    _Ons15501OutRemoteChassisName_Type()
)
ons15501OutRemoteChassisName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ons15501OutRemoteChassisName.setStatus("current")
if mibBuilder.loadTexts:
    ons15501OutRemoteChassisName.setDescription("Manager initialized string value to identify the chassis associated with remote connection for optical output. ons15501OutRemoteChassisName would be a ZERO length string if the output link is disabled. To disable the output link details set ons15501OutRemoteChassisName to ZERO length string and ons15501OutRemoteAgentIpAddr to 0.0.0.0.")
_Ons15501OutRemotePortName_Type = DisplayString
_Ons15501OutRemotePortName_Object = MibScalar
ons15501OutRemotePortName = _Ons15501OutRemotePortName_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 22),
    _Ons15501OutRemotePortName_Type()
)
ons15501OutRemotePortName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ons15501OutRemotePortName.setStatus("current")
if mibBuilder.loadTexts:
    ons15501OutRemotePortName.setDescription("Manager initialized string value to identify the the port (on remote chassis) associated with remote connection for optical output. ons15501OutRemotePortName would be a ZERO length string if the output link is disabled. To disable the output link details set ons15501OutRemoteChassisName to ZERO length string and ons15501OutRemoteAgentIpAddr to 0.0.0.0.")
_Ons15501OutRemoteAgentIpAddr_Type = IpAddress
_Ons15501OutRemoteAgentIpAddr_Object = MibScalar
ons15501OutRemoteAgentIpAddr = _Ons15501OutRemoteAgentIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 23),
    _Ons15501OutRemoteAgentIpAddr_Type()
)
ons15501OutRemoteAgentIpAddr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ons15501OutRemoteAgentIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    ons15501OutRemoteAgentIpAddr.setDescription("Manager initialized string value to identify the network address to be used to reach the SNMP agent entity containing information about the port and chassis using optical output. ons15501OutRemoteAgentIpAddr would be a 0.0.0.0 if the output link is disabled. To disable the output link entry set ons15501OutRemoteChassisName to ZERO length string and ons15501OutRemoteAgentIpAddr to 0.0.0.0.")
_Ons15501SysAlarmStatus_Type = Ons15501AlarmStatus
_Ons15501SysAlarmStatus_Object = MibScalar
ons15501SysAlarmStatus = _Ons15501SysAlarmStatus_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 24),
    _Ons15501SysAlarmStatus_Type()
)
ons15501SysAlarmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501SysAlarmStatus.setStatus("current")
if mibBuilder.loadTexts:
    ons15501SysAlarmStatus.setDescription("Provides the highest severity alarm currently active.")
_Ons15501SysDateAndTime_Type = DateAndTime
_Ons15501SysDateAndTime_Object = MibScalar
ons15501SysDateAndTime = _Ons15501SysDateAndTime_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 1, 25),
    _Ons15501SysDateAndTime_Type()
)
ons15501SysDateAndTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ons15501SysDateAndTime.setStatus("current")
if mibBuilder.loadTexts:
    ons15501SysDateAndTime.setDescription("The date and time of the System. The write will not succeed if the administrative state for NTP (ons15501NTPAdminStatus) is 'enabled'. Setting this attribute will autmatically change values for ons15501TrapLogEntryDateAndTime and ons15501ActAlarmDateAndTime.")
_Ons15501Attr_ObjectIdentity = ObjectIdentity
ons15501Attr = _Ons15501Attr_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 2)
)
_Ons15501InputOpticalPower_Type = Ons15501TenthdB
_Ons15501InputOpticalPower_Object = MibScalar
ons15501InputOpticalPower = _Ons15501InputOpticalPower_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 2, 1),
    _Ons15501InputOpticalPower_Type()
)
ons15501InputOpticalPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501InputOpticalPower.setStatus("current")
if mibBuilder.loadTexts:
    ons15501InputOpticalPower.setUnits("dBm")
if mibBuilder.loadTexts:
    ons15501InputOpticalPower.setDescription("The optical power being fed into the Amplifier.")


class _Ons15501InputOpticalPowerMean_Type(Ons15501TenthdB):
    """Custom type ons15501InputOpticalPowerMean based on Ons15501TenthdB"""
    subtypeSpec = Ons15501TenthdB.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-100, 0),
    )


_Ons15501InputOpticalPowerMean_Type.__name__ = "Ons15501TenthdB"
_Ons15501InputOpticalPowerMean_Object = MibScalar
ons15501InputOpticalPowerMean = _Ons15501InputOpticalPowerMean_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 2, 2),
    _Ons15501InputOpticalPowerMean_Type()
)
ons15501InputOpticalPowerMean.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ons15501InputOpticalPowerMean.setStatus("current")
if mibBuilder.loadTexts:
    ons15501InputOpticalPowerMean.setUnits("dBm")
if mibBuilder.loadTexts:
    ons15501InputOpticalPowerMean.setDescription("Mean value for input optical power. If the input optical power falls below the mean value by more than trigger (see ons15501InputOpticalPowerTrigger) an alarm is generated. The alarm is cleared when the input optical power is back within 90% of trigger from the mean.")


class _Ons15501InputOpticalPowerTrigger_Type(Ons15501TenthdB):
    """Custom type ons15501InputOpticalPowerTrigger based on Ons15501TenthdB"""
    subtypeSpec = Ons15501TenthdB.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 200),
    )


_Ons15501InputOpticalPowerTrigger_Type.__name__ = "Ons15501TenthdB"
_Ons15501InputOpticalPowerTrigger_Object = MibScalar
ons15501InputOpticalPowerTrigger = _Ons15501InputOpticalPowerTrigger_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 2, 3),
    _Ons15501InputOpticalPowerTrigger_Type()
)
ons15501InputOpticalPowerTrigger.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ons15501InputOpticalPowerTrigger.setStatus("current")
if mibBuilder.loadTexts:
    ons15501InputOpticalPowerTrigger.setUnits("dB")
if mibBuilder.loadTexts:
    ons15501InputOpticalPowerTrigger.setDescription("Trigger defines the max deviation allowed from the mean, without an alarm being generated. Once an alarm is generated, it is not cleared until the input optical power falls back within 90% of the trigger value from the mean. Please also refer to ons15501InputOpticalPowerMean above. ")
_Ons15501OutputOpticalPower_Type = Ons15501TenthdB
_Ons15501OutputOpticalPower_Object = MibScalar
ons15501OutputOpticalPower = _Ons15501OutputOpticalPower_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 2, 4),
    _Ons15501OutputOpticalPower_Type()
)
ons15501OutputOpticalPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501OutputOpticalPower.setStatus("current")
if mibBuilder.loadTexts:
    ons15501OutputOpticalPower.setUnits("dBm")
if mibBuilder.loadTexts:
    ons15501OutputOpticalPower.setDescription("The measured value for raw optical power being generated at the output of the Amplifier.")
_Ons15501OutputSignalPower_Type = Ons15501TenthdB
_Ons15501OutputSignalPower_Object = MibScalar
ons15501OutputSignalPower = _Ons15501OutputSignalPower_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 2, 5),
    _Ons15501OutputSignalPower_Type()
)
ons15501OutputSignalPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501OutputSignalPower.setStatus("current")
if mibBuilder.loadTexts:
    ons15501OutputSignalPower.setUnits("dBm")
if mibBuilder.loadTexts:
    ons15501OutputSignalPower.setDescription("The optical signal power at the output of the Amplifier. The value of this attribute triggers the alarm, based on mean value and trigger as defined by ons15501OutputSignalPowerMean and ons15501OutputSignalPowerTrigger. This value is internally calculated using the following formula. ons15501OutputSignalPower = ons15501OpticalPowerGain + ons15501InputOpticalPower At very low ons15501InputOpticalPower (below -16 dBm), the ons15501OutputSignalPower has significant difference from ons15501OutputOpticalPower while at higher input power (ons15501InputOpticalPower) they are closer. Following graph captures the difference (for a 17 dBm EDFA) (dashes '-'/'_' denote optical output power while dots '.' denote signal output power) ^ | .- | .- | .- +5 dBm | .- | .- Optical | _.- power / | _ -. Signal |_ _ - . power | . | . | . -17 dBm +-----------------------+--------------> -29 dBm -10 dBm Input Optical Power ")


class _Ons15501OutputSignalPowerMean_Type(Ons15501TenthdB):
    """Custom type ons15501OutputSignalPowerMean based on Ons15501TenthdB"""
    subtypeSpec = Ons15501TenthdB.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-60, 0),
    )


_Ons15501OutputSignalPowerMean_Type.__name__ = "Ons15501TenthdB"
_Ons15501OutputSignalPowerMean_Object = MibScalar
ons15501OutputSignalPowerMean = _Ons15501OutputSignalPowerMean_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 2, 6),
    _Ons15501OutputSignalPowerMean_Type()
)
ons15501OutputSignalPowerMean.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ons15501OutputSignalPowerMean.setStatus("current")
if mibBuilder.loadTexts:
    ons15501OutputSignalPowerMean.setUnits("dBm")
if mibBuilder.loadTexts:
    ons15501OutputSignalPowerMean.setDescription("Mean value for output optical power. If the output signal power falls below (or goes above) the mean value by more than trigger (see ons15501OutputSignalPowerTrigger) an alarm is generated. The alarm is cleared when the output optical power is back within 90% of trigger from the mean.")


class _Ons15501OutputSignalPowerTrigger_Type(Ons15501TenthdB):
    """Custom type ons15501OutputSignalPowerTrigger based on Ons15501TenthdB"""
    subtypeSpec = Ons15501TenthdB.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 180),
    )


_Ons15501OutputSignalPowerTrigger_Type.__name__ = "Ons15501TenthdB"
_Ons15501OutputSignalPowerTrigger_Object = MibScalar
ons15501OutputSignalPowerTrigger = _Ons15501OutputSignalPowerTrigger_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 2, 7),
    _Ons15501OutputSignalPowerTrigger_Type()
)
ons15501OutputSignalPowerTrigger.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ons15501OutputSignalPowerTrigger.setStatus("current")
if mibBuilder.loadTexts:
    ons15501OutputSignalPowerTrigger.setUnits("dB")
if mibBuilder.loadTexts:
    ons15501OutputSignalPowerTrigger.setDescription("Trigger defines the max deviation allowed from the mean, without an alarm being generated. Once an alarm is generated, it is not cleared until the output signal power falls back within 90% of the trigger value from the mean. Please also refer to ons15501OutputSignalPowerMean above. ")


class _Ons15501ConfigOpticalGain_Type(Ons15501TenthdB):
    """Custom type ons15501ConfigOpticalGain based on Ons15501TenthdB"""
    subtypeSpec = Ons15501TenthdB.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(70, 175),
    )


_Ons15501ConfigOpticalGain_Type.__name__ = "Ons15501TenthdB"
_Ons15501ConfigOpticalGain_Object = MibScalar
ons15501ConfigOpticalGain = _Ons15501ConfigOpticalGain_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 2, 8),
    _Ons15501ConfigOpticalGain_Type()
)
ons15501ConfigOpticalGain.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ons15501ConfigOpticalGain.setStatus("current")
if mibBuilder.loadTexts:
    ons15501ConfigOpticalGain.setUnits("dB")
if mibBuilder.loadTexts:
    ons15501ConfigOpticalGain.setDescription("The configured value for power gain.")
_Ons15501OpticalPowerGain_Type = Ons15501TenthdB
_Ons15501OpticalPowerGain_Object = MibScalar
ons15501OpticalPowerGain = _Ons15501OpticalPowerGain_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 2, 9),
    _Ons15501OpticalPowerGain_Type()
)
ons15501OpticalPowerGain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501OpticalPowerGain.setStatus("current")
if mibBuilder.loadTexts:
    ons15501OpticalPowerGain.setUnits("dB")
if mibBuilder.loadTexts:
    ons15501OpticalPowerGain.setDescription("The measured value for power gain. This value does not include the amplification noise that is significant for low input signals.")


class _Ons15501GainTrigger_Type(Ons15501TenthdB):
    """Custom type ons15501GainTrigger based on Ons15501TenthdB"""
    subtypeSpec = Ons15501TenthdB.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 20),
    )


_Ons15501GainTrigger_Type.__name__ = "Ons15501TenthdB"
_Ons15501GainTrigger_Object = MibScalar
ons15501GainTrigger = _Ons15501GainTrigger_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 2, 10),
    _Ons15501GainTrigger_Type()
)
ons15501GainTrigger.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ons15501GainTrigger.setStatus("current")
if mibBuilder.loadTexts:
    ons15501GainTrigger.setUnits("dB")
if mibBuilder.loadTexts:
    ons15501GainTrigger.setDescription("The gain deviation allowed from the configured gain before an alarm is asserted. The alarm is not cleared, until measured gain(ons15501OpticalPowerGain) is back within 90% of ons15501GainTrigger from configured gain (ons15501ConfigOpticalGain). ")
_Ons15501PowerSupply1Level_Type = Ons15501TenthVolt
_Ons15501PowerSupply1Level_Object = MibScalar
ons15501PowerSupply1Level = _Ons15501PowerSupply1Level_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 2, 11),
    _Ons15501PowerSupply1Level_Type()
)
ons15501PowerSupply1Level.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501PowerSupply1Level.setStatus("current")
if mibBuilder.loadTexts:
    ons15501PowerSupply1Level.setUnits("volts")
if mibBuilder.loadTexts:
    ons15501PowerSupply1Level.setDescription("The voltage fed through power supply 1. The value of the attribute is 10 times the the value in volts.")
_Ons15501PowerSupply2Level_Type = Ons15501TenthVolt
_Ons15501PowerSupply2Level_Object = MibScalar
ons15501PowerSupply2Level = _Ons15501PowerSupply2Level_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 2, 12),
    _Ons15501PowerSupply2Level_Type()
)
ons15501PowerSupply2Level.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501PowerSupply2Level.setStatus("current")
if mibBuilder.loadTexts:
    ons15501PowerSupply2Level.setUnits("volts")
if mibBuilder.loadTexts:
    ons15501PowerSupply2Level.setDescription("The voltage fed through power supply 2. The value of the attribute is 10 times the the value in volts.")
_Ons15501LaserStatus_Type = Ons15501AlarmStatus
_Ons15501LaserStatus_Object = MibScalar
ons15501LaserStatus = _Ons15501LaserStatus_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 2, 13),
    _Ons15501LaserStatus_Type()
)
ons15501LaserStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501LaserStatus.setStatus("current")
if mibBuilder.loadTexts:
    ons15501LaserStatus.setDescription("Gives the status of the laser pumps.")
_Ons15501DevAmbTemp_Type = Ons15501TenthCentigrade
_Ons15501DevAmbTemp_Object = MibScalar
ons15501DevAmbTemp = _Ons15501DevAmbTemp_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 2, 14),
    _Ons15501DevAmbTemp_Type()
)
ons15501DevAmbTemp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501DevAmbTemp.setStatus("current")
if mibBuilder.loadTexts:
    ons15501DevAmbTemp.setUnits("degrees C")
if mibBuilder.loadTexts:
    ons15501DevAmbTemp.setDescription("The ambient temperature for the device. ")


class _Ons15501DevAmbTempMean_Type(Ons15501TenthCentigrade):
    """Custom type ons15501DevAmbTempMean based on Ons15501TenthCentigrade"""
    subtypeSpec = Ons15501TenthCentigrade.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(200, 400),
    )


_Ons15501DevAmbTempMean_Type.__name__ = "Ons15501TenthCentigrade"
_Ons15501DevAmbTempMean_Object = MibScalar
ons15501DevAmbTempMean = _Ons15501DevAmbTempMean_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 2, 15),
    _Ons15501DevAmbTempMean_Type()
)
ons15501DevAmbTempMean.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ons15501DevAmbTempMean.setStatus("current")
if mibBuilder.loadTexts:
    ons15501DevAmbTempMean.setUnits("degrees C")
if mibBuilder.loadTexts:
    ons15501DevAmbTempMean.setDescription("Mean value for temperature. If the temperature falls below (or goes above) the mean value by more than trigger level (see ons15501DevAmbTempTrigger) an alarm is generated. The alarm is cleared when the temperature is back within 90% of trigger value, from the mean. ")


class _Ons15501DevAmbTempTrigger_Type(Ons15501TenthCentigrade):
    """Custom type ons15501DevAmbTempTrigger based on Ons15501TenthCentigrade"""
    subtypeSpec = Ons15501TenthCentigrade.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(200, 300),
    )


_Ons15501DevAmbTempTrigger_Type.__name__ = "Ons15501TenthCentigrade"
_Ons15501DevAmbTempTrigger_Object = MibScalar
ons15501DevAmbTempTrigger = _Ons15501DevAmbTempTrigger_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 2, 16),
    _Ons15501DevAmbTempTrigger_Type()
)
ons15501DevAmbTempTrigger.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ons15501DevAmbTempTrigger.setStatus("current")
if mibBuilder.loadTexts:
    ons15501DevAmbTempTrigger.setUnits("degrees C")
if mibBuilder.loadTexts:
    ons15501DevAmbTempTrigger.setDescription("Please refer to ons15501DevAmbTempMean above. Trigger defines the max deviation allowed from the mean, without an alarm being generated. Once an alarm is generated, it is not cleared until the temperature falls back within 90% of the value. ")
_Ons15501PowerSupply1Status_Type = Ons15501AlarmStatus
_Ons15501PowerSupply1Status_Object = MibScalar
ons15501PowerSupply1Status = _Ons15501PowerSupply1Status_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 2, 17),
    _Ons15501PowerSupply1Status_Type()
)
ons15501PowerSupply1Status.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501PowerSupply1Status.setStatus("current")
if mibBuilder.loadTexts:
    ons15501PowerSupply1Status.setDescription("Gives the status of power supply one.")
_Ons15501PowerSupply2Status_Type = Ons15501AlarmStatus
_Ons15501PowerSupply2Status_Object = MibScalar
ons15501PowerSupply2Status = _Ons15501PowerSupply2Status_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 2, 18),
    _Ons15501PowerSupply2Status_Type()
)
ons15501PowerSupply2Status.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501PowerSupply2Status.setStatus("current")
if mibBuilder.loadTexts:
    ons15501PowerSupply2Status.setDescription("Gives the status of power supply two.")
_Ons15501Alarms_ObjectIdentity = ObjectIdentity
ons15501Alarms = _Ons15501Alarms_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3)
)


class _Ons15501LastTrapIndex_Type(Unsigned32):
    """Custom type ons15501LastTrapIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32767),
    )


_Ons15501LastTrapIndex_Type.__name__ = "Unsigned32"
_Ons15501LastTrapIndex_Object = MibScalar
ons15501LastTrapIndex = _Ons15501LastTrapIndex_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 1),
    _Ons15501LastTrapIndex_Type()
)
ons15501LastTrapIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501LastTrapIndex.setStatus("current")
if mibBuilder.loadTexts:
    ons15501LastTrapIndex.setDescription("The value of ons15501TrapLogEntryIndex, used while logging the most recent trap. Goes back to 1, after reaching the max value. The trap log table is a circular list with the most recent entry at index given by this attribute. On restart of the unit, the value is reset to 1.")
_Ons15501TrapLogTable_Object = MibTable
ons15501TrapLogTable = _Ons15501TrapLogTable_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 2)
)
if mibBuilder.loadTexts:
    ons15501TrapLogTable.setStatus("current")
if mibBuilder.loadTexts:
    ons15501TrapLogTable.setDescription("Table for last N traps (N = 100 in most cases). Please refer to ons15501LastTrapIndex for details on how this table is organized.")
_Ons15501TrapLogEntry_Object = MibTableRow
ons15501TrapLogEntry = _Ons15501TrapLogEntry_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 2, 1)
)
ons15501TrapLogEntry.setIndexNames(
    (0, "ONS15501-MIB", "ons15501TrapLogEntryIndex"),
)
if mibBuilder.loadTexts:
    ons15501TrapLogEntry.setStatus("current")
if mibBuilder.loadTexts:
    ons15501TrapLogEntry.setDescription("Entry for a trap")


class _Ons15501TrapLogEntryIndex_Type(Unsigned32):
    """Custom type ons15501TrapLogEntryIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32767),
    )


_Ons15501TrapLogEntryIndex_Type.__name__ = "Unsigned32"
_Ons15501TrapLogEntryIndex_Object = MibTableColumn
ons15501TrapLogEntryIndex = _Ons15501TrapLogEntryIndex_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 2, 1, 1),
    _Ons15501TrapLogEntryIndex_Type()
)
ons15501TrapLogEntryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ons15501TrapLogEntryIndex.setStatus("current")
if mibBuilder.loadTexts:
    ons15501TrapLogEntryIndex.setDescription("index field for this entry. Actual range at run time is ons15501TrapCounter to ons15501TrapCounter - N + 1 or 1 (whichever is higher)")
_Ons15501TrapLogEntryTrapType_Type = Ons15501TrapTypeEnumeration
_Ons15501TrapLogEntryTrapType_Object = MibTableColumn
ons15501TrapLogEntryTrapType = _Ons15501TrapLogEntryTrapType_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 2, 1, 2),
    _Ons15501TrapLogEntryTrapType_Type()
)
ons15501TrapLogEntryTrapType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501TrapLogEntryTrapType.setStatus("current")
if mibBuilder.loadTexts:
    ons15501TrapLogEntryTrapType.setDescription("The type of trap. See the definition of Ons15501TrapTypeEnumeration for possible values.")
_Ons15501TrapLogEntryDirection_Type = Ons15501TrapDirectionEnumeration
_Ons15501TrapLogEntryDirection_Object = MibTableColumn
ons15501TrapLogEntryDirection = _Ons15501TrapLogEntryDirection_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 2, 1, 3),
    _Ons15501TrapLogEntryDirection_Type()
)
ons15501TrapLogEntryDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501TrapLogEntryDirection.setStatus("current")
if mibBuilder.loadTexts:
    ons15501TrapLogEntryDirection.setDescription("Whether the trap is being asserted or cleared. Please note that some traps don't have a direction. (e.g. configuration changed).")
_Ons15501TrapLogEntryTimeStamp_Type = TimeStamp
_Ons15501TrapLogEntryTimeStamp_Object = MibTableColumn
ons15501TrapLogEntryTimeStamp = _Ons15501TrapLogEntryTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 2, 1, 4),
    _Ons15501TrapLogEntryTimeStamp_Type()
)
ons15501TrapLogEntryTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501TrapLogEntryTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    ons15501TrapLogEntryTimeStamp.setDescription("The value of sysUpTime when the entry was placed in the log.")
_Ons15501TrapLogEntryDateAndTime_Type = DateAndTime
_Ons15501TrapLogEntryDateAndTime_Object = MibTableColumn
ons15501TrapLogEntryDateAndTime = _Ons15501TrapLogEntryDateAndTime_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 2, 1, 5),
    _Ons15501TrapLogEntryDateAndTime_Type()
)
ons15501TrapLogEntryDateAndTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501TrapLogEntryDateAndTime.setStatus("current")
if mibBuilder.loadTexts:
    ons15501TrapLogEntryDateAndTime.setDescription("The local date and time at which the entry was placed in the log.")
_Ons15501TrapLogEntryPhyIndex_Type = PhysicalIndex
_Ons15501TrapLogEntryPhyIndex_Object = MibTableColumn
ons15501TrapLogEntryPhyIndex = _Ons15501TrapLogEntryPhyIndex_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 2, 1, 6),
    _Ons15501TrapLogEntryPhyIndex_Type()
)
ons15501TrapLogEntryPhyIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501TrapLogEntryPhyIndex.setStatus("current")
if mibBuilder.loadTexts:
    ons15501TrapLogEntryPhyIndex.setDescription("Provides entPhysicalIndex value for the physical entity corresponding to the trap entry.")
_Ons15501TrapLogEntrySeverity_Type = Ons15501AlarmStatus
_Ons15501TrapLogEntrySeverity_Object = MibTableColumn
ons15501TrapLogEntrySeverity = _Ons15501TrapLogEntrySeverity_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 2, 1, 7),
    _Ons15501TrapLogEntrySeverity_Type()
)
ons15501TrapLogEntrySeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501TrapLogEntrySeverity.setStatus("current")
if mibBuilder.loadTexts:
    ons15501TrapLogEntrySeverity.setDescription("Provides the severity level corresponding to this trap entry.")
_Ons15501ActiveAlarmTable_Object = MibTable
ons15501ActiveAlarmTable = _Ons15501ActiveAlarmTable_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 3)
)
if mibBuilder.loadTexts:
    ons15501ActiveAlarmTable.setStatus("current")
if mibBuilder.loadTexts:
    ons15501ActiveAlarmTable.setDescription("Table for currently active alarm conditions. This table is effectively the list of traps that have been asserted but not cleared.")
_Ons15501ActiveAlarmEntry_Object = MibTableRow
ons15501ActiveAlarmEntry = _Ons15501ActiveAlarmEntry_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 3, 1)
)
ons15501ActiveAlarmEntry.setIndexNames(
    (0, "ONS15501-MIB", "ons15501ActAlarmType"),
)
if mibBuilder.loadTexts:
    ons15501ActiveAlarmEntry.setStatus("current")
if mibBuilder.loadTexts:
    ons15501ActiveAlarmEntry.setDescription("Entry for an active alarm condition. For each alarm condition present on the equipment, there would be an entry in the table.")
_Ons15501ActAlarmType_Type = Ons15501TrapTypeEnumeration
_Ons15501ActAlarmType_Object = MibTableColumn
ons15501ActAlarmType = _Ons15501ActAlarmType_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 3, 1, 1),
    _Ons15501ActAlarmType_Type()
)
ons15501ActAlarmType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ons15501ActAlarmType.setStatus("current")
if mibBuilder.loadTexts:
    ons15501ActAlarmType.setDescription("Index field for ons15501ActiveAlarmTable. Presence of an entry implies that the specific alarm type is active on the unit.")
_Ons15501ActAlarmTimeStamp_Type = TimeStamp
_Ons15501ActAlarmTimeStamp_Object = MibTableColumn
ons15501ActAlarmTimeStamp = _Ons15501ActAlarmTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 3, 1, 2),
    _Ons15501ActAlarmTimeStamp_Type()
)
ons15501ActAlarmTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501ActAlarmTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    ons15501ActAlarmTimeStamp.setDescription("The time since when the alarm is active.")
_Ons15501ActAlarmDateAndTime_Type = DateAndTime
_Ons15501ActAlarmDateAndTime_Object = MibTableColumn
ons15501ActAlarmDateAndTime = _Ons15501ActAlarmDateAndTime_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 3, 1, 3),
    _Ons15501ActAlarmDateAndTime_Type()
)
ons15501ActAlarmDateAndTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501ActAlarmDateAndTime.setStatus("current")
if mibBuilder.loadTexts:
    ons15501ActAlarmDateAndTime.setDescription("The local date and time since when the alarm is active")
_Ons15501ActAlarmPhyIndex_Type = PhysicalIndex
_Ons15501ActAlarmPhyIndex_Object = MibTableColumn
ons15501ActAlarmPhyIndex = _Ons15501ActAlarmPhyIndex_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 3, 1, 4),
    _Ons15501ActAlarmPhyIndex_Type()
)
ons15501ActAlarmPhyIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501ActAlarmPhyIndex.setStatus("current")
if mibBuilder.loadTexts:
    ons15501ActAlarmPhyIndex.setDescription("Provides entPhysicalIndex value for the physical entity corresponding to the alarm entry.")
_Ons15501ActAlarmSeverity_Type = Ons15501AlarmStatus
_Ons15501ActAlarmSeverity_Object = MibTableColumn
ons15501ActAlarmSeverity = _Ons15501ActAlarmSeverity_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 3, 1, 5),
    _Ons15501ActAlarmSeverity_Type()
)
ons15501ActAlarmSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501ActAlarmSeverity.setStatus("current")
if mibBuilder.loadTexts:
    ons15501ActAlarmSeverity.setDescription("Provides the severity level corresponding to this alarm entry.")
_Ons15501TrapDescriptionTable_Object = MibTable
ons15501TrapDescriptionTable = _Ons15501TrapDescriptionTable_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 4)
)
if mibBuilder.loadTexts:
    ons15501TrapDescriptionTable.setStatus("current")
if mibBuilder.loadTexts:
    ons15501TrapDescriptionTable.setDescription("Table for mapping the Ons15501TrapTypeEnumeration values to their textual information.")
_Ons15501TrapDescriptionEntry_Object = MibTableRow
ons15501TrapDescriptionEntry = _Ons15501TrapDescriptionEntry_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 4, 1)
)
ons15501TrapDescriptionEntry.setIndexNames(
    (0, "ONS15501-MIB", "ons15501TrapTypeValue"),
)
if mibBuilder.loadTexts:
    ons15501TrapDescriptionEntry.setStatus("current")
if mibBuilder.loadTexts:
    ons15501TrapDescriptionEntry.setDescription("Entry for textual information about traps.")
_Ons15501TrapTypeValue_Type = Ons15501TrapTypeEnumeration
_Ons15501TrapTypeValue_Object = MibTableColumn
ons15501TrapTypeValue = _Ons15501TrapTypeValue_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 4, 1, 1),
    _Ons15501TrapTypeValue_Type()
)
ons15501TrapTypeValue.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ons15501TrapTypeValue.setStatus("current")
if mibBuilder.loadTexts:
    ons15501TrapTypeValue.setDescription("Index field for this entry.")
_Ons15501TrapDescription_Type = DisplayString
_Ons15501TrapDescription_Object = MibTableColumn
ons15501TrapDescription = _Ons15501TrapDescription_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 4, 1, 2),
    _Ons15501TrapDescription_Type()
)
ons15501TrapDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501TrapDescription.setStatus("current")
if mibBuilder.loadTexts:
    ons15501TrapDescription.setDescription("The textual information corresponding to the ons15501TrapTypeValue.")
_Ons15501TrapSeverity_Type = Ons15501AlarmStatus
_Ons15501TrapSeverity_Object = MibTableColumn
ons15501TrapSeverity = _Ons15501TrapSeverity_Object(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 3, 4, 1, 3),
    _Ons15501TrapSeverity_Type()
)
ons15501TrapSeverity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ons15501TrapSeverity.setStatus("current")
if mibBuilder.loadTexts:
    ons15501TrapSeverity.setDescription("Provides the default severity level corresponding to the ons15501TrapTypeValue.")
_Ons15501Notification_ObjectIdentity = ObjectIdentity
ons15501Notification = _Ons15501Notification_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 4)
)
_Ons15501NotificationPrefix_ObjectIdentity = ObjectIdentity
ons15501NotificationPrefix = _Ons15501NotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 4, 0)
)
_Ons15501OIDs_ObjectIdentity = ObjectIdentity
ons15501OIDs = _Ons15501OIDs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 5)
)
_Ons15501OIDSystem_ObjectIdentity = ObjectIdentity
ons15501OIDSystem = _Ons15501OIDSystem_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 5, 1)
)
_Ons15501OIDEntity_ObjectIdentity = ObjectIdentity
ons15501OIDEntity = _Ons15501OIDEntity_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 5, 2)
)
_Ons15501OIDChasiss_ObjectIdentity = ObjectIdentity
ons15501OIDChasiss = _Ons15501OIDChasiss_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 5, 2, 1)
)
_Ons15501OIDInPort_ObjectIdentity = ObjectIdentity
ons15501OIDInPort = _Ons15501OIDInPort_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 5, 2, 2)
)
_Ons15501OIDOutPort_ObjectIdentity = ObjectIdentity
ons15501OIDOutPort = _Ons15501OIDOutPort_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 5, 2, 3)
)
_Ons15501OIDPowerSupply_ObjectIdentity = ObjectIdentity
ons15501OIDPowerSupply = _Ons15501OIDPowerSupply_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 5, 2, 4)
)
_Ons15501OIDChassisAC_ObjectIdentity = ObjectIdentity
ons15501OIDChassisAC = _Ons15501OIDChassisAC_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 5, 2, 5)
)
_Ons15501OIDPowerSupplyAC_ObjectIdentity = ObjectIdentity
ons15501OIDPowerSupplyAC = _Ons15501OIDPowerSupplyAC_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 5, 2, 6)
)
_Ons15501OIDSystemAC_ObjectIdentity = ObjectIdentity
ons15501OIDSystemAC = _Ons15501OIDSystemAC_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 5, 3)
)
_Ons15501MIBConformance_ObjectIdentity = ObjectIdentity
ons15501MIBConformance = _Ons15501MIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 6)
)
_Ons15501MIBCompliances_ObjectIdentity = ObjectIdentity
ons15501MIBCompliances = _Ons15501MIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 6, 1)
)
_Ons15501MIBGroups_ObjectIdentity = ObjectIdentity
ons15501MIBGroups = _Ons15501MIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 6, 2)
)

# Managed Objects groups

ons15501SysInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 6, 2, 1)
)
ons15501SysInfoGroup.setObjects(
      *(("ONS15501-MIB", "ons15501SysDevFlash1Image"),
        ("ONS15501-MIB", "ons15501SysDevFlash2Image"),
        ("ONS15501-MIB", "ons15501SysDevFlash3Image"),
        ("ONS15501-MIB", "ons15501SysSwDownload"),
        ("ONS15501-MIB", "ons15501SysSwDownloadStatus"),
        ("ONS15501-MIB", "ons15501SysConfiguredImage"),
        ("ONS15501-MIB", "ons15501SysDevActiveImage"),
        ("ONS15501-MIB", "ons15501SysAlarmStatus"),
        ("ONS15501-MIB", "ons15501PrimaryNTP"),
        ("ONS15501-MIB", "ons15501SecondaryNTP"),
        ("ONS15501-MIB", "ons15501NTPAdminStatus"),
        ("ONS15501-MIB", "ons15501NTPOperationalStatus"),
        ("ONS15501-MIB", "ons15501CLEICode"),
        ("ONS15501-MIB", "ons15501InRemoteInfoUpdateTime"),
        ("ONS15501-MIB", "ons15501InRemoteChassisName"),
        ("ONS15501-MIB", "ons15501InRemotePortName"),
        ("ONS15501-MIB", "ons15501InRemoteAgentIpAddr"),
        ("ONS15501-MIB", "ons15501OutRemoteInfoUpdateTime"),
        ("ONS15501-MIB", "ons15501OutRemoteChassisName"),
        ("ONS15501-MIB", "ons15501OutRemotePortName"),
        ("ONS15501-MIB", "ons15501OutRemoteAgentIpAddr"),
        ("ONS15501-MIB", "ons15501LastConfigChangeTime"),
        ("ONS15501-MIB", "ons15501ActiveSoftwareVer"),
        ("ONS15501-MIB", "ons15501SysDeviceManagerList"))
)
if mibBuilder.loadTexts:
    ons15501SysInfoGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ons15501SysInfoGroup.setDescription("The basic group defines objects which are common to all Embedded Linux product series of Synchronous equipment.")

ons15501TrapLogGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 6, 2, 2)
)
ons15501TrapLogGroup.setObjects(
      *(("ONS15501-MIB", "ons15501LastTrapIndex"),
        ("ONS15501-MIB", "ons15501TrapLogEntryTrapType"),
        ("ONS15501-MIB", "ons15501TrapLogEntryDirection"),
        ("ONS15501-MIB", "ons15501TrapLogEntryTimeStamp"),
        ("ONS15501-MIB", "ons15501TrapLogEntryDateAndTime"),
        ("ONS15501-MIB", "ons15501TrapLogEntryPhyIndex"),
        ("ONS15501-MIB", "ons15501TrapLogEntrySeverity"))
)
if mibBuilder.loadTexts:
    ons15501TrapLogGroup.setStatus("current")
if mibBuilder.loadTexts:
    ons15501TrapLogGroup.setDescription("The trap attribute group provides the trap logs. These attributes are also used in trap notifications.")

ons15501ActiveAlarmGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 6, 2, 3)
)
ons15501ActiveAlarmGroup.setObjects(
      *(("ONS15501-MIB", "ons15501ActAlarmPhyIndex"),
        ("ONS15501-MIB", "ons15501ActAlarmTimeStamp"),
        ("ONS15501-MIB", "ons15501ActAlarmDateAndTime"),
        ("ONS15501-MIB", "ons15501ActAlarmSeverity"))
)
if mibBuilder.loadTexts:
    ons15501ActiveAlarmGroup.setStatus("current")
if mibBuilder.loadTexts:
    ons15501ActiveAlarmGroup.setDescription("The alarm attribute group provides the list of active alarms")

ons15501TrapDescriptionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 6, 2, 4)
)
ons15501TrapDescriptionGroup.setObjects(
      *(("ONS15501-MIB", "ons15501TrapDescription"),
        ("ONS15501-MIB", "ons15501TrapSeverity"))
)
if mibBuilder.loadTexts:
    ons15501TrapDescriptionGroup.setStatus("current")
if mibBuilder.loadTexts:
    ons15501TrapDescriptionGroup.setDescription("The trap description attribute group provides the mapping from trap type to textual information about the trap.")

ons15501FinalAttrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 6, 2, 5)
)
ons15501FinalAttrGroup.setObjects(
      *(("ONS15501-MIB", "ons15501InputOpticalPower"),
        ("ONS15501-MIB", "ons15501InputOpticalPowerMean"),
        ("ONS15501-MIB", "ons15501InputOpticalPowerTrigger"),
        ("ONS15501-MIB", "ons15501OutputOpticalPower"),
        ("ONS15501-MIB", "ons15501OutputSignalPower"),
        ("ONS15501-MIB", "ons15501OutputSignalPowerMean"),
        ("ONS15501-MIB", "ons15501OutputSignalPowerTrigger"),
        ("ONS15501-MIB", "ons15501ConfigOpticalGain"),
        ("ONS15501-MIB", "ons15501OpticalPowerGain"),
        ("ONS15501-MIB", "ons15501PowerSupply1Level"),
        ("ONS15501-MIB", "ons15501PowerSupply2Level"),
        ("ONS15501-MIB", "ons15501DevAmbTemp"),
        ("ONS15501-MIB", "ons15501DevAmbTempMean"),
        ("ONS15501-MIB", "ons15501DevAmbTempTrigger"),
        ("ONS15501-MIB", "ons15501LaserStatus"),
        ("ONS15501-MIB", "ons15501GainTrigger"))
)
if mibBuilder.loadTexts:
    ons15501FinalAttrGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ons15501FinalAttrGroup.setDescription("The ons15501 group of attributes models the parameters in the EDFA.")

ons15501CoreAttrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 6, 2, 7)
)
ons15501CoreAttrGroup.setObjects(
      *(("ONS15501-MIB", "ons15501InputOpticalPower"),
        ("ONS15501-MIB", "ons15501InputOpticalPowerMean"),
        ("ONS15501-MIB", "ons15501InputOpticalPowerTrigger"),
        ("ONS15501-MIB", "ons15501OutputOpticalPower"),
        ("ONS15501-MIB", "ons15501OutputSignalPower"),
        ("ONS15501-MIB", "ons15501OutputSignalPowerMean"),
        ("ONS15501-MIB", "ons15501OutputSignalPowerTrigger"),
        ("ONS15501-MIB", "ons15501ConfigOpticalGain"),
        ("ONS15501-MIB", "ons15501OpticalPowerGain"),
        ("ONS15501-MIB", "ons15501DevAmbTemp"),
        ("ONS15501-MIB", "ons15501DevAmbTempMean"),
        ("ONS15501-MIB", "ons15501DevAmbTempTrigger"),
        ("ONS15501-MIB", "ons15501LaserStatus"),
        ("ONS15501-MIB", "ons15501GainTrigger"))
)
if mibBuilder.loadTexts:
    ons15501CoreAttrGroup.setStatus("current")
if mibBuilder.loadTexts:
    ons15501CoreAttrGroup.setDescription("The ons15501 group of attributes models the parameters in the EDFA. The power supply related attributes are not part of this group.")

ons15501PowerSupplyStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 6, 2, 8)
)
ons15501PowerSupplyStatusGroup.setObjects(
      *(("ONS15501-MIB", "ons15501PowerSupply1Status"),
        ("ONS15501-MIB", "ons15501PowerSupply2Status"))
)
if mibBuilder.loadTexts:
    ons15501PowerSupplyStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    ons15501PowerSupplyStatusGroup.setDescription("The ons15501 group of attributes models the status of power supplies. The support for status was introduced in version 4.0.")

ons15501PowerSupplyLevelGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 6, 2, 9)
)
ons15501PowerSupplyLevelGroup.setObjects(
      *(("ONS15501-MIB", "ons15501PowerSupply1Level"),
        ("ONS15501-MIB", "ons15501PowerSupply2Level"))
)
if mibBuilder.loadTexts:
    ons15501PowerSupplyLevelGroup.setStatus("current")
if mibBuilder.loadTexts:
    ons15501PowerSupplyLevelGroup.setDescription("The ons15501 group of attributes provides the voltage level of power supplies. It is available only for DC series of ONS15501.")

ons15501SysInfoGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 6, 2, 10)
)
ons15501SysInfoGroup2.setObjects(
      *(("ONS15501-MIB", "ons15501SysDevFlash1Image"),
        ("ONS15501-MIB", "ons15501SysDevFlash2Image"),
        ("ONS15501-MIB", "ons15501SysDevFlash3Image"),
        ("ONS15501-MIB", "ons15501SysSwDownload"),
        ("ONS15501-MIB", "ons15501SysSwDownloadStatus"),
        ("ONS15501-MIB", "ons15501SysConfiguredImage"),
        ("ONS15501-MIB", "ons15501SysDevActiveImage"),
        ("ONS15501-MIB", "ons15501SysAlarmStatus"),
        ("ONS15501-MIB", "ons15501PrimaryNTP"),
        ("ONS15501-MIB", "ons15501SecondaryNTP"),
        ("ONS15501-MIB", "ons15501NTPAdminStatus"),
        ("ONS15501-MIB", "ons15501NTPOperationalStatus"),
        ("ONS15501-MIB", "ons15501CLEICode"),
        ("ONS15501-MIB", "ons15501InRemoteInfoUpdateTime"),
        ("ONS15501-MIB", "ons15501InRemoteChassisName"),
        ("ONS15501-MIB", "ons15501InRemotePortName"),
        ("ONS15501-MIB", "ons15501InRemoteAgentIpAddr"),
        ("ONS15501-MIB", "ons15501OutRemoteInfoUpdateTime"),
        ("ONS15501-MIB", "ons15501OutRemoteChassisName"),
        ("ONS15501-MIB", "ons15501OutRemotePortName"),
        ("ONS15501-MIB", "ons15501OutRemoteAgentIpAddr"),
        ("ONS15501-MIB", "ons15501LastConfigChangeTime"),
        ("ONS15501-MIB", "ons15501ActiveSoftwareVer"),
        ("ONS15501-MIB", "ons15501SysDeviceManagerList"),
        ("ONS15501-MIB", "ons15501SysDateAndTime"))
)
if mibBuilder.loadTexts:
    ons15501SysInfoGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ons15501SysInfoGroup2.setDescription("The basic group defines objects which are common to all Embedded Linux product series of Synchronous equipment.")


# Notification objects

ons15501GenericNotificationTrap = NotificationType(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 4, 0, 1)
)
ons15501GenericNotificationTrap.setObjects(
      *(("ONS15501-MIB", "ons15501LastTrapIndex"),
        ("ONS15501-MIB", "ons15501TrapLogEntryTrapType"),
        ("ONS15501-MIB", "ons15501TrapLogEntryDirection"),
        ("ONS15501-MIB", "ons15501TrapLogEntryPhyIndex"),
        ("ONS15501-MIB", "ons15501TrapLogEntrySeverity"))
)
if mibBuilder.loadTexts:
    ons15501GenericNotificationTrap.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ons15501GenericNotificationTrap.setDescription("This notification is generated whenever a bitmap change is observed on any of the monitored equipment, or when a change has to be notified.")


# Notifications groups

ons15501FinalNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 6, 2, 6)
)
ons15501FinalNotificationsGroup.setObjects(
    ("ONS15501-MIB", "ons15501GenericNotificationTrap")
)
if mibBuilder.loadTexts:
    ons15501FinalNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ons15501FinalNotificationsGroup.setDescription("The notification that carries all the exception information.")


# Agent capabilities


# Module compliance

ons15501FinalCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 6, 1, 1)
)
ons15501FinalCompliance.setObjects(
      *(("ONS15501-MIB", "ons15501SysInfoGroup"),
        ("ONS15501-MIB", "ons15501FinalAttrGroup"),
        ("ONS15501-MIB", "ons15501TrapLogGroup"),
        ("ONS15501-MIB", "ons15501ActiveAlarmGroup"),
        ("ONS15501-MIB", "ons15501TrapDescriptionGroup"),
        ("ONS15501-MIB", "ons15501FinalNotificationsGroup"))
)
if mibBuilder.loadTexts:
    ons15501FinalCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ons15501FinalCompliance.setDescription("The compliance statement for final release ONS15501.")

ons15501Rel4Compliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 1869, 11, 11, 6, 1, 2)
)
ons15501Rel4Compliance.setObjects(
      *(("ONS15501-MIB", "ons15501SysInfoGroup2"),
        ("ONS15501-MIB", "ons15501CoreAttrGroup"),
        ("ONS15501-MIB", "ons15501TrapLogGroup"),
        ("ONS15501-MIB", "ons15501ActiveAlarmGroup"),
        ("ONS15501-MIB", "ons15501TrapDescriptionGroup"),
        ("ONS15501-MIB", "ons15501FinalNotificationsGroup"),
        ("ONS15501-MIB", "ons15501PowerSupplyStatusGroup"),
        ("ONS15501-MIB", "ons15501PowerSupplyLevelGroup"))
)
if mibBuilder.loadTexts:
    ons15501Rel4Compliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ons15501Rel4Compliance.setDescription("The compliance statement for 4.0 release ONS15501.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ONS15501-MIB",
    **{"Ons15501ImageDnLoadStatus": Ons15501ImageDnLoadStatus,
       "Ons15501AdminStatus": Ons15501AdminStatus,
       "Ons15501NTPStatus": Ons15501NTPStatus,
       "Ons15501TenthVolt": Ons15501TenthVolt,
       "Ons15501TenthdB": Ons15501TenthdB,
       "Ons15501TenthCentigrade": Ons15501TenthCentigrade,
       "Ons15501AlarmStatus": Ons15501AlarmStatus,
       "Ons15501TrapTypeEnumeration": Ons15501TrapTypeEnumeration,
       "Ons15501TrapDirectionEnumeration": Ons15501TrapDirectionEnumeration,
       "synchronous": synchronous,
       "synEmbLx": synEmbLx,
       "ons15501MIB": ons15501MIB,
       "ons15501Sys": ons15501Sys,
       "ons15501SysDevFlash1Image": ons15501SysDevFlash1Image,
       "ons15501SysDevFlash2Image": ons15501SysDevFlash2Image,
       "ons15501SysDevFlash3Image": ons15501SysDevFlash3Image,
       "ons15501SysSwDownload": ons15501SysSwDownload,
       "ons15501SysDevActiveImage": ons15501SysDevActiveImage,
       "ons15501SysDeviceManagerList": ons15501SysDeviceManagerList,
       "ons15501SysSwDownloadStatus": ons15501SysSwDownloadStatus,
       "ons15501SysConfiguredImage": ons15501SysConfiguredImage,
       "ons15501CLEICode": ons15501CLEICode,
       "ons15501PrimaryNTP": ons15501PrimaryNTP,
       "ons15501SecondaryNTP": ons15501SecondaryNTP,
       "ons15501NTPAdminStatus": ons15501NTPAdminStatus,
       "ons15501NTPOperationalStatus": ons15501NTPOperationalStatus,
       "ons15501ActiveSoftwareVer": ons15501ActiveSoftwareVer,
       "ons15501LastConfigChangeTime": ons15501LastConfigChangeTime,
       "ons15501InRemoteInfoUpdateTime": ons15501InRemoteInfoUpdateTime,
       "ons15501InRemoteChassisName": ons15501InRemoteChassisName,
       "ons15501InRemotePortName": ons15501InRemotePortName,
       "ons15501InRemoteAgentIpAddr": ons15501InRemoteAgentIpAddr,
       "ons15501OutRemoteInfoUpdateTime": ons15501OutRemoteInfoUpdateTime,
       "ons15501OutRemoteChassisName": ons15501OutRemoteChassisName,
       "ons15501OutRemotePortName": ons15501OutRemotePortName,
       "ons15501OutRemoteAgentIpAddr": ons15501OutRemoteAgentIpAddr,
       "ons15501SysAlarmStatus": ons15501SysAlarmStatus,
       "ons15501SysDateAndTime": ons15501SysDateAndTime,
       "ons15501Attr": ons15501Attr,
       "ons15501InputOpticalPower": ons15501InputOpticalPower,
       "ons15501InputOpticalPowerMean": ons15501InputOpticalPowerMean,
       "ons15501InputOpticalPowerTrigger": ons15501InputOpticalPowerTrigger,
       "ons15501OutputOpticalPower": ons15501OutputOpticalPower,
       "ons15501OutputSignalPower": ons15501OutputSignalPower,
       "ons15501OutputSignalPowerMean": ons15501OutputSignalPowerMean,
       "ons15501OutputSignalPowerTrigger": ons15501OutputSignalPowerTrigger,
       "ons15501ConfigOpticalGain": ons15501ConfigOpticalGain,
       "ons15501OpticalPowerGain": ons15501OpticalPowerGain,
       "ons15501GainTrigger": ons15501GainTrigger,
       "ons15501PowerSupply1Level": ons15501PowerSupply1Level,
       "ons15501PowerSupply2Level": ons15501PowerSupply2Level,
       "ons15501LaserStatus": ons15501LaserStatus,
       "ons15501DevAmbTemp": ons15501DevAmbTemp,
       "ons15501DevAmbTempMean": ons15501DevAmbTempMean,
       "ons15501DevAmbTempTrigger": ons15501DevAmbTempTrigger,
       "ons15501PowerSupply1Status": ons15501PowerSupply1Status,
       "ons15501PowerSupply2Status": ons15501PowerSupply2Status,
       "ons15501Alarms": ons15501Alarms,
       "ons15501LastTrapIndex": ons15501LastTrapIndex,
       "ons15501TrapLogTable": ons15501TrapLogTable,
       "ons15501TrapLogEntry": ons15501TrapLogEntry,
       "ons15501TrapLogEntryIndex": ons15501TrapLogEntryIndex,
       "ons15501TrapLogEntryTrapType": ons15501TrapLogEntryTrapType,
       "ons15501TrapLogEntryDirection": ons15501TrapLogEntryDirection,
       "ons15501TrapLogEntryTimeStamp": ons15501TrapLogEntryTimeStamp,
       "ons15501TrapLogEntryDateAndTime": ons15501TrapLogEntryDateAndTime,
       "ons15501TrapLogEntryPhyIndex": ons15501TrapLogEntryPhyIndex,
       "ons15501TrapLogEntrySeverity": ons15501TrapLogEntrySeverity,
       "ons15501ActiveAlarmTable": ons15501ActiveAlarmTable,
       "ons15501ActiveAlarmEntry": ons15501ActiveAlarmEntry,
       "ons15501ActAlarmType": ons15501ActAlarmType,
       "ons15501ActAlarmTimeStamp": ons15501ActAlarmTimeStamp,
       "ons15501ActAlarmDateAndTime": ons15501ActAlarmDateAndTime,
       "ons15501ActAlarmPhyIndex": ons15501ActAlarmPhyIndex,
       "ons15501ActAlarmSeverity": ons15501ActAlarmSeverity,
       "ons15501TrapDescriptionTable": ons15501TrapDescriptionTable,
       "ons15501TrapDescriptionEntry": ons15501TrapDescriptionEntry,
       "ons15501TrapTypeValue": ons15501TrapTypeValue,
       "ons15501TrapDescription": ons15501TrapDescription,
       "ons15501TrapSeverity": ons15501TrapSeverity,
       "ons15501Notification": ons15501Notification,
       "ons15501NotificationPrefix": ons15501NotificationPrefix,
       "ons15501GenericNotificationTrap": ons15501GenericNotificationTrap,
       "ons15501OIDs": ons15501OIDs,
       "ons15501OIDSystem": ons15501OIDSystem,
       "ons15501OIDEntity": ons15501OIDEntity,
       "ons15501OIDChasiss": ons15501OIDChasiss,
       "ons15501OIDInPort": ons15501OIDInPort,
       "ons15501OIDOutPort": ons15501OIDOutPort,
       "ons15501OIDPowerSupply": ons15501OIDPowerSupply,
       "ons15501OIDChassisAC": ons15501OIDChassisAC,
       "ons15501OIDPowerSupplyAC": ons15501OIDPowerSupplyAC,
       "ons15501OIDSystemAC": ons15501OIDSystemAC,
       "ons15501MIBConformance": ons15501MIBConformance,
       "ons15501MIBCompliances": ons15501MIBCompliances,
       "ons15501FinalCompliance": ons15501FinalCompliance,
       "ons15501Rel4Compliance": ons15501Rel4Compliance,
       "ons15501MIBGroups": ons15501MIBGroups,
       "ons15501SysInfoGroup": ons15501SysInfoGroup,
       "ons15501TrapLogGroup": ons15501TrapLogGroup,
       "ons15501ActiveAlarmGroup": ons15501ActiveAlarmGroup,
       "ons15501TrapDescriptionGroup": ons15501TrapDescriptionGroup,
       "ons15501FinalAttrGroup": ons15501FinalAttrGroup,
       "ons15501FinalNotificationsGroup": ons15501FinalNotificationsGroup,
       "ons15501CoreAttrGroup": ons15501CoreAttrGroup,
       "ons15501PowerSupplyStatusGroup": ons15501PowerSupplyStatusGroup,
       "ons15501PowerSupplyLevelGroup": ons15501PowerSupplyLevelGroup,
       "ons15501SysInfoGroup2": ons15501SysInfoGroup2}
)
