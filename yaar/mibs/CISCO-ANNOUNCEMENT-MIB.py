# SNMP MIB module (CISCO-ANNOUNCEMENT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ANNOUNCEMENT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:29 2026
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

(cmgwIndex,) = mibBuilder.importSymbols(
    "CISCO-MEDIA-GATEWAY-MIB",
    "cmgwIndex")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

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
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoAnnouncementMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888)
)
if mibBuilder.loadTexts:
    ciscoAnnouncementMIB.setRevisions(
        ("2003-03-25 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoAnnouncementMIB.setLastUpdated("200303250000Z")
if mibBuilder.loadTexts:
    ciscoAnnouncementMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAnnouncementMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice-gateway@cisco.com")
if mibBuilder.loadTexts:
    ciscoAnnouncementMIB.setDescription("This MIB defines the objects for announcement system supported on media gateway. With announcement system setup, media gateway will have the capability to play pre-recorded audio files. The audio files can be played in either direction over existing connections (calls) or towards the Time Division Multiplexed (TDM) network on a TDM endpoint that is terminated on the media gateway. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoAnnouncementMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoAnnouncementMIBNotifs = _CiscoAnnouncementMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 0)
)
_CiscoAnnouncementMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAnnouncementMIBObjects = _CiscoAnnouncementMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1)
)
_CannoGeneric_ObjectIdentity = ObjectIdentity
cannoGeneric = _CannoGeneric_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1)
)
_CannoControlConfig_ObjectIdentity = ObjectIdentity
cannoControlConfig = _CannoControlConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 1)
)
_CannoControlTable_Object = MibTable
cannoControlTable = _CannoControlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cannoControlTable.setStatus("current")
if mibBuilder.loadTexts:
    cannoControlTable.setDescription("The MIB objects in this table are used to control the announcement system of media gateway. ")
_CannoControlEntry_Object = MibTableRow
cannoControlEntry = _CannoControlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 1, 1, 1)
)
cannoControlEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
)
if mibBuilder.loadTexts:
    cannoControlEntry.setStatus("current")
if mibBuilder.loadTexts:
    cannoControlEntry.setDescription("An entry in this table contains the control parameters of the announcement system on media gateway. ")


class _CannoAudioFileServerName_Type(SnmpAdminString):
    """Custom type cannoAudioFileServerName based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CannoAudioFileServerName_Type.__name__ = "SnmpAdminString"
_CannoAudioFileServerName_Object = MibTableColumn
cannoAudioFileServerName = _CannoAudioFileServerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 1, 1, 1, 1),
    _CannoAudioFileServerName_Type()
)
cannoAudioFileServerName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cannoAudioFileServerName.setStatus("current")
if mibBuilder.loadTexts:
    cannoAudioFileServerName.setDescription("This object specifies the domain name of an announcement file server that resides in an IP network and is reachable from the media gateway. The default value of this object is NULL string(size is 0). Before using any object in this table, this object should be configured to non NULL. ")


class _CannoDnResolution_Type(Integer32):
    """Custom type cannoDnResolution based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("internalOnly", 1),
          ("externalOnly", 2))
    )


_CannoDnResolution_Type.__name__ = "Integer32"
_CannoDnResolution_Object = MibTableColumn
cannoDnResolution = _CannoDnResolution_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 1, 1, 1, 2),
    _CannoDnResolution_Type()
)
cannoDnResolution.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cannoDnResolution.setStatus("current")
if mibBuilder.loadTexts:
    cannoDnResolution.setDescription("This object specifies the domain name resolution for the domain name of the Announcement File server which is specified by the cannoAudioFileServerName object. If this object is set to internalOnly(1), the IP address associated with the file server (cannoAudioFileServerName) will be determined by the cannoIpAddress object. ")


class _CannoIpAddressType_Type(InetAddressType):
    """Custom type cannoIpAddressType based on InetAddressType"""
    defaultValue = 1


_CannoIpAddressType_Type.__name__ = "InetAddressType"
_CannoIpAddressType_Object = MibTableColumn
cannoIpAddressType = _CannoIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 1, 1, 1, 3),
    _CannoIpAddressType_Type()
)
cannoIpAddressType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cannoIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cannoIpAddressType.setDescription("This object specifies the IP address type of cannoIpAddress. This object is not applicable when cannoDnResolution is set to externalOnly(2). ")


class _CannoIpAddress_Type(InetAddress):
    """Custom type cannoIpAddress based on InetAddress"""
    defaultHexValue = "00000000"


_CannoIpAddress_Type.__name__ = "InetAddress"
_CannoIpAddress_Object = MibTableColumn
cannoIpAddress = _CannoIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 1, 1, 1, 4),
    _CannoIpAddress_Type()
)
cannoIpAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cannoIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cannoIpAddress.setDescription("This object specifies the IP address associated with the cannoAudioFileServerName. This object is not applicable when cannoDnResolution is set to externalOnly(2). ")


class _CannoAgeTime_Type(Unsigned32):
    """Custom type cannoAgeTime based on Unsigned32"""
    defaultValue = 10080

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CannoAgeTime_Type.__name__ = "Unsigned32"
_CannoAgeTime_Object = MibTableColumn
cannoAgeTime = _CannoAgeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 1, 1, 1, 5),
    _CannoAgeTime_Type()
)
cannoAgeTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cannoAgeTime.setStatus("current")
if mibBuilder.loadTexts:
    cannoAgeTime.setUnits("minutes")
if mibBuilder.loadTexts:
    cannoAgeTime.setDescription("This object specifies the maximum life-span(in minutes) of the dynamic announcement files in the cache. A dynamic announcement file starts aging as soon as it is brought into the cache from the file server. When a dynamic file age crosses the 'cannoAgeTime' threshold, the file will be removed from the cache. The value zero time specifies that 'cannoAgeTime' is disabled. ")


class _CannoSubDirPath_Type(SnmpAdminString):
    """Custom type cannoSubDirPath based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CannoSubDirPath_Type.__name__ = "SnmpAdminString"
_CannoSubDirPath_Object = MibTableColumn
cannoSubDirPath = _CannoSubDirPath_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 1, 1, 1, 6),
    _CannoSubDirPath_Type()
)
cannoSubDirPath.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cannoSubDirPath.setStatus("current")
if mibBuilder.loadTexts:
    cannoSubDirPath.setDescription("This object specifies the directory path under the default TFTP directory in the Announcement File server for announcement files. The individual characters in cannoSubDirPath may be alphanumeric characters, forward slashes, backward slashes, periods, dashes, and underscores, but no embedded spaces. The last character of cannoSubDirPath must not be a dash. ")


class _CannoReqTimeout_Type(Unsigned32):
    """Custom type cannoReqTimeout based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 50),
    )


_CannoReqTimeout_Type.__name__ = "Unsigned32"
_CannoReqTimeout_Object = MibTableColumn
cannoReqTimeout = _CannoReqTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 1, 1, 1, 7),
    _CannoReqTimeout_Type()
)
cannoReqTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cannoReqTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cannoReqTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cannoReqTimeout.setDescription("This object specifies the time for a play announcement request to be serviced. The cannoReqTimeout is the time within which an announcement must start playing after receiving announcement request. If the announcement system cannot start playing the announcement within cannoReqTimeout seconds since the request was received, the play request will be aborted. The value zero time specifies that 'cannoReqTimeout' is disabled. ")


class _CannoMaxPermanent_Type(Unsigned32):
    """Custom type cannoMaxPermanent based on Unsigned32"""
    defaultValue = 41

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 500),
    )


_CannoMaxPermanent_Type.__name__ = "Unsigned32"
_CannoMaxPermanent_Object = MibTableColumn
cannoMaxPermanent = _CannoMaxPermanent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 1, 1, 1, 8),
    _CannoMaxPermanent_Type()
)
cannoMaxPermanent.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cannoMaxPermanent.setStatus("current")
if mibBuilder.loadTexts:
    cannoMaxPermanent.setDescription("This object specifies the maximum number of permanent announcement files that can be added to the media gateway. The space on media gateway cache is reserved for the cannoMaxPermanent number of permanent announcement files and the permanent announcement files should be stored on media gateway cache forever until to be deleted. The value zero specifies that media gateway only support dynamic announcement file. ")
_CannoAudioFileConfig_ObjectIdentity = ObjectIdentity
cannoAudioFileConfig = _CannoAudioFileConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 2)
)
_CannoAudioFileTable_Object = MibTable
cannoAudioFileTable = _CannoAudioFileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cannoAudioFileTable.setStatus("current")
if mibBuilder.loadTexts:
    cannoAudioFileTable.setDescription("The MIB objects in this table contain information to manage audio announcement files. ")
_CannoAudioFileEntry_Object = MibTableRow
cannoAudioFileEntry = _CannoAudioFileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 2, 1, 1)
)
cannoAudioFileEntry.setIndexNames(
    (0, "CISCO-MEDIA-GATEWAY-MIB", "cmgwIndex"),
    (0, "CISCO-ANNOUNCEMENT-MIB", "cannoAudioFileNumber"),
)
if mibBuilder.loadTexts:
    cannoAudioFileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cannoAudioFileEntry.setDescription("Each entry in the cannoAudioFileTable consists of management information for a specific announcement file, which include file descriptor, name, type, age, duration, number of cycles, status. ")


class _CannoAudioFileNumber_Type(Unsigned32):
    """Custom type cannoAudioFileNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 9999),
    )


_CannoAudioFileNumber_Type.__name__ = "Unsigned32"
_CannoAudioFileNumber_Object = MibTableColumn
cannoAudioFileNumber = _CannoAudioFileNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 2, 1, 1, 1),
    _CannoAudioFileNumber_Type()
)
cannoAudioFileNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cannoAudioFileNumber.setStatus("current")
if mibBuilder.loadTexts:
    cannoAudioFileNumber.setDescription("A unique index to identify announcement file to be used in media gateway. ")


class _CannoAudioFileDescr_Type(SnmpAdminString):
    """Custom type cannoAudioFileDescr based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CannoAudioFileDescr_Type.__name__ = "SnmpAdminString"
_CannoAudioFileDescr_Object = MibTableColumn
cannoAudioFileDescr = _CannoAudioFileDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 2, 1, 1, 2),
    _CannoAudioFileDescr_Type()
)
cannoAudioFileDescr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cannoAudioFileDescr.setStatus("current")
if mibBuilder.loadTexts:
    cannoAudioFileDescr.setDescription("A textual string containing information about the audio file. User can store any information to this object such as which customer using this audio file, usage of the audio file, etc.. ")


class _CannoAudioFileName_Type(SnmpAdminString):
    """Custom type cannoAudioFileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CannoAudioFileName_Type.__name__ = "SnmpAdminString"
_CannoAudioFileName_Object = MibTableColumn
cannoAudioFileName = _CannoAudioFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 2, 1, 1, 3),
    _CannoAudioFileName_Type()
)
cannoAudioFileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cannoAudioFileName.setStatus("current")
if mibBuilder.loadTexts:
    cannoAudioFileName.setDescription("This object specifies the name of a valid announcement file which has been stored in cannoAudioFileTable. This file name may include path or subdirectory information. The individual characters in this name may be alphanumeric characters, forward slashes, backward slashes, periods, dashes, and underscores, but no embedded spaces. The last character of the name must not be a dash or a forward slash. ")


class _CannoAudioFileStatus_Type(Integer32):
    """Custom type cannoAudioFileStatus based on Integer32"""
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
        *(("cached", 1),
          ("loading", 2),
          ("invalidFile", 3),
          ("loadFailed", 4),
          ("notCached", 5))
    )


_CannoAudioFileStatus_Type.__name__ = "Integer32"
_CannoAudioFileStatus_Object = MibTableColumn
cannoAudioFileStatus = _CannoAudioFileStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 2, 1, 1, 4),
    _CannoAudioFileStatus_Type()
)
cannoAudioFileStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cannoAudioFileStatus.setStatus("current")
if mibBuilder.loadTexts:
    cannoAudioFileStatus.setDescription("This object indicates the status of the the audio file: cached (1): the file successfully downloaded to media gateway cache cache is the memory on media gateway which is used to store announcement files. loading (2): the file in process of downloading invalidFile(3): the file on Announcement File server is too large or corrupted loadFailed (4): timeout when trying to download the file notCached (5): the file is not in cache Note: The cache is the memory on media gateway which is used to store announcement files. Some of space on the cache is reserved for the permanent announcement files (refer to 'cannoMaxPermanent'), the rest of cache is for the dynamic announcement files. The 'notCached' is applicable only for the dynamic announcement files in the following cases: 1. The dynamic file age reaches to 'cannoAgeTime', the status of the file will be changed from 'cached' to 'notCached'. 2. If the cache is full for the dynamic files, and if user try to add a new dynamic file, the one of the dynamic files on cache will be removed by LRU algorithm. The status of that file will be changed from 'cached' to 'notCached'. 3. If there is no space for the dynamic files (whole cache is reserved for the permanent file), the status of the dynamic files is set to 'notCached'. ")


class _CannoAudioFileOperStatus_Type(Integer32):
    """Custom type cannoAudioFileOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("inPlaying", 1),
          ("notPlaying", 2),
          ("delPending", 3))
    )


_CannoAudioFileOperStatus_Type.__name__ = "Integer32"
_CannoAudioFileOperStatus_Object = MibTableColumn
cannoAudioFileOperStatus = _CannoAudioFileOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 2, 1, 1, 5),
    _CannoAudioFileOperStatus_Type()
)
cannoAudioFileOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cannoAudioFileOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cannoAudioFileOperStatus.setDescription("This object indicates the current operational status of the entry: inPlaying (1): the file is in playing notPlaying (2): the file is not in playing delPending (3): deletion is pending because the file is in playing ")


class _CannoAudioFilePlayNoc_Type(Unsigned32):
    """Custom type cannoAudioFilePlayNoc based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CannoAudioFilePlayNoc_Type.__name__ = "Unsigned32"
_CannoAudioFilePlayNoc_Object = MibTableColumn
cannoAudioFilePlayNoc = _CannoAudioFilePlayNoc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 2, 1, 1, 6),
    _CannoAudioFilePlayNoc_Type()
)
cannoAudioFilePlayNoc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cannoAudioFilePlayNoc.setStatus("current")
if mibBuilder.loadTexts:
    cannoAudioFilePlayNoc.setDescription("This object specifies number of cycles the announcement file is played. This object is used only when the Play Announcement signal from the MGC does not include a 'cannoAudioFilePlayNoc' parameter. The value zero is used to represent an announcement that continuously plays or loops. ")


class _CannoAudioFileDuration_Type(Unsigned32):
    """Custom type cannoAudioFileDuration based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CannoAudioFileDuration_Type.__name__ = "Unsigned32"
_CannoAudioFileDuration_Object = MibTableColumn
cannoAudioFileDuration = _CannoAudioFileDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 2, 1, 1, 7),
    _CannoAudioFileDuration_Type()
)
cannoAudioFileDuration.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cannoAudioFileDuration.setStatus("current")
if mibBuilder.loadTexts:
    cannoAudioFileDuration.setUnits("10 milliseconds")
if mibBuilder.loadTexts:
    cannoAudioFileDuration.setDescription("This object indicates the duration to play the announcement for one cycle, it is applicable only for the fixed announcement play. This object is used only when the Play Announcement signal from the MGC does not include a 'cannoAudioFileDuration' parameter. For the fixed announcement play, the 'cannoAudioFilePlayNoc' and the 'cannoAudioFileDuration' are used together to determine how long the announcement is to be played. The value zero indicates that this is a variable announcement play and only the 'cannoAudioFilePlayNoc' is used to determine the play time. ")


class _CannoAudioFileType_Type(Integer32):
    """Custom type cannoAudioFileType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("dynamic", 1),
          ("permanent", 2))
    )


_CannoAudioFileType_Type.__name__ = "Integer32"
_CannoAudioFileType_Object = MibTableColumn
cannoAudioFileType = _CannoAudioFileType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 2, 1, 1, 8),
    _CannoAudioFileType_Type()
)
cannoAudioFileType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cannoAudioFileType.setStatus("current")
if mibBuilder.loadTexts:
    cannoAudioFileType.setDescription("This object specifies announcement file type. dynamic(1) : Dynamic file can be removed from cache if file age(cannoAudioFileAge) reaches cannoAgeTime or according to LRU algorithm when cache is full permanent(2): Permanent file should be stored on cache forever except to be deleted. The max number of permanent file can be stored on cache is determined by cannoMaxPermanent. ")


class _CannoAudioFileAge_Type(Unsigned32):
    """Custom type cannoAudioFileAge based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CannoAudioFileAge_Type.__name__ = "Unsigned32"
_CannoAudioFileAge_Object = MibTableColumn
cannoAudioFileAge = _CannoAudioFileAge_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 2, 1, 1, 9),
    _CannoAudioFileAge_Type()
)
cannoAudioFileAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cannoAudioFileAge.setStatus("current")
if mibBuilder.loadTexts:
    cannoAudioFileAge.setUnits("minutes")
if mibBuilder.loadTexts:
    cannoAudioFileAge.setDescription("This object indicates that announcement file age in cache, it is only for dynamic file. A dynamic announcement file starts aging as soon as it is brought into the cache from the Announcement File server. When the 'cannoAudioFileAge' reach to 'cannoAgeTime', then the file will be removed from cache. This object is not applicable for two cases: (1)For the permanent files, because the the permanent files should be stored on cache forever except to be deleted. (2)The 'cannoAgeTime' is set to zero which means the cannoAgeTime is infinite and 'cannoAudioFileAge' can never reach the cannoAgeTime. ")


class _CannoAudioFileAdminDeletion_Type(Integer32):
    """Custom type cannoAudioFileAdminDeletion based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("gracefully", 1),
          ("forcefully", 2))
    )


_CannoAudioFileAdminDeletion_Type.__name__ = "Integer32"
_CannoAudioFileAdminDeletion_Object = MibTableColumn
cannoAudioFileAdminDeletion = _CannoAudioFileAdminDeletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 2, 1, 1, 10),
    _CannoAudioFileAdminDeletion_Type()
)
cannoAudioFileAdminDeletion.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cannoAudioFileAdminDeletion.setStatus("current")
if mibBuilder.loadTexts:
    cannoAudioFileAdminDeletion.setDescription("This object specifies entry deletion behavior: gracefully(1): gateway will not stop the current announcement file playing (till it completes) while deleting this entry. forcefully(2): gateway will immediately stop current announcement file playing while deleting this entry ")
_CannoAudioFileRowStatus_Type = RowStatus
_CannoAudioFileRowStatus_Object = MibTableColumn
cannoAudioFileRowStatus = _CannoAudioFileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 1, 1, 2, 1, 1, 11),
    _CannoAudioFileRowStatus_Type()
)
cannoAudioFileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cannoAudioFileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cannoAudioFileRowStatus.setDescription("This object is used to create or delete an entry. The mandatory objects for creating an entry in this table: 'cannoAudioFileName' The following objects are not allowed to be modified after the entry to be added: 'cannoAudioFileName' 'cannoAudioFileType' ")
_CiscoAnnouncementMIBConformance_ObjectIdentity = ObjectIdentity
ciscoAnnouncementMIBConformance = _CiscoAnnouncementMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 2)
)
_CannoMIBCompliances_ObjectIdentity = ObjectIdentity
cannoMIBCompliances = _CannoMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 2, 1)
)
_CannoMIBGroups_ObjectIdentity = ObjectIdentity
cannoMIBGroups = _CannoMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 2, 2)
)

# Managed Objects groups

cannoControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 2, 2, 1)
)
cannoControlGroup.setObjects(
      *(("CISCO-ANNOUNCEMENT-MIB", "cannoAudioFileServerName"),
        ("CISCO-ANNOUNCEMENT-MIB", "cannoDnResolution"),
        ("CISCO-ANNOUNCEMENT-MIB", "cannoIpAddressType"),
        ("CISCO-ANNOUNCEMENT-MIB", "cannoIpAddress"),
        ("CISCO-ANNOUNCEMENT-MIB", "cannoAgeTime"),
        ("CISCO-ANNOUNCEMENT-MIB", "cannoSubDirPath"),
        ("CISCO-ANNOUNCEMENT-MIB", "cannoReqTimeout"),
        ("CISCO-ANNOUNCEMENT-MIB", "cannoMaxPermanent"))
)
if mibBuilder.loadTexts:
    cannoControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cannoControlGroup.setDescription("This group contains objects related to announcement system control on media gateway. ")

cannoAudioFileGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 2, 2, 2)
)
cannoAudioFileGroup.setObjects(
      *(("CISCO-ANNOUNCEMENT-MIB", "cannoAudioFileDescr"),
        ("CISCO-ANNOUNCEMENT-MIB", "cannoAudioFileName"),
        ("CISCO-ANNOUNCEMENT-MIB", "cannoAudioFileStatus"),
        ("CISCO-ANNOUNCEMENT-MIB", "cannoAudioFileOperStatus"),
        ("CISCO-ANNOUNCEMENT-MIB", "cannoAudioFilePlayNoc"),
        ("CISCO-ANNOUNCEMENT-MIB", "cannoAudioFileDuration"),
        ("CISCO-ANNOUNCEMENT-MIB", "cannoAudioFileType"),
        ("CISCO-ANNOUNCEMENT-MIB", "cannoAudioFileAge"),
        ("CISCO-ANNOUNCEMENT-MIB", "cannoAudioFileAdminDeletion"),
        ("CISCO-ANNOUNCEMENT-MIB", "cannoAudioFileRowStatus"))
)
if mibBuilder.loadTexts:
    cannoAudioFileGroup.setStatus("current")
if mibBuilder.loadTexts:
    cannoAudioFileGroup.setDescription("This group contains objects related to announcement files on media gateway. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cannoMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 8888, 2, 1, 1)
)
cannoMIBCompliance.setObjects(
      *(("CISCO-ANNOUNCEMENT-MIB", "cannoControlGroup"),
        ("CISCO-ANNOUNCEMENT-MIB", "cannoAudioFileGroup"))
)
if mibBuilder.loadTexts:
    cannoMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cannoMIBCompliance.setDescription(" The compliance statement for Announcement File")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ANNOUNCEMENT-MIB",
    **{"ciscoAnnouncementMIB": ciscoAnnouncementMIB,
       "ciscoAnnouncementMIBNotifs": ciscoAnnouncementMIBNotifs,
       "ciscoAnnouncementMIBObjects": ciscoAnnouncementMIBObjects,
       "cannoGeneric": cannoGeneric,
       "cannoControlConfig": cannoControlConfig,
       "cannoControlTable": cannoControlTable,
       "cannoControlEntry": cannoControlEntry,
       "cannoAudioFileServerName": cannoAudioFileServerName,
       "cannoDnResolution": cannoDnResolution,
       "cannoIpAddressType": cannoIpAddressType,
       "cannoIpAddress": cannoIpAddress,
       "cannoAgeTime": cannoAgeTime,
       "cannoSubDirPath": cannoSubDirPath,
       "cannoReqTimeout": cannoReqTimeout,
       "cannoMaxPermanent": cannoMaxPermanent,
       "cannoAudioFileConfig": cannoAudioFileConfig,
       "cannoAudioFileTable": cannoAudioFileTable,
       "cannoAudioFileEntry": cannoAudioFileEntry,
       "cannoAudioFileNumber": cannoAudioFileNumber,
       "cannoAudioFileDescr": cannoAudioFileDescr,
       "cannoAudioFileName": cannoAudioFileName,
       "cannoAudioFileStatus": cannoAudioFileStatus,
       "cannoAudioFileOperStatus": cannoAudioFileOperStatus,
       "cannoAudioFilePlayNoc": cannoAudioFilePlayNoc,
       "cannoAudioFileDuration": cannoAudioFileDuration,
       "cannoAudioFileType": cannoAudioFileType,
       "cannoAudioFileAge": cannoAudioFileAge,
       "cannoAudioFileAdminDeletion": cannoAudioFileAdminDeletion,
       "cannoAudioFileRowStatus": cannoAudioFileRowStatus,
       "ciscoAnnouncementMIBConformance": ciscoAnnouncementMIBConformance,
       "cannoMIBCompliances": cannoMIBCompliances,
       "cannoMIBCompliance": cannoMIBCompliance,
       "cannoMIBGroups": cannoMIBGroups,
       "cannoControlGroup": cannoControlGroup,
       "cannoAudioFileGroup": cannoAudioFileGroup}
)
