# SNMP MIB module (NTPv4-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\NTPv4-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:36:12 2026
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

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")

(Utf8String,) = mibBuilder.importSymbols(
    "SYSAPPL-MIB",
    "Utf8String")


# MODULE-IDENTITY

ntpSnmpMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 197)
)
if mibBuilder.loadTexts:
    ntpSnmpMIB.setRevisions(
        ("2010-05-17 00:00",)
    )
if mibBuilder.loadTexts:
    ntpSnmpMIB.setLastUpdated("201005170000Z")
if mibBuilder.loadTexts:
    ntpSnmpMIB.setOrganization("The IETF NTP Working Group (ntpwg)")
if mibBuilder.loadTexts:
    ntpSnmpMIB.setContactInfo("WG Email: ntpwg@lists.ntp.isc.org Subscribe: https://lists.ntp.isc.org/mailman/listinfo/ntpwg Heiko Gerstung Meinberg Funkuhren Gmbh & Co. KG Lange Wand 9 Bad Pyrmont 31812 Germany Phone: +49 5281 9309 25 Email: heiko.gerstung@meinberg.de Chris Elliott 1516 Kent St. Durham, NC 27707 USA Phone: +1-919-308-1216 Email: chelliot@pobox.com Brian Haberman 11100 Johns Hopkins Road Laurel, MD 20723 USA Phone: +1-443-778-1319 Email: brian@innovationslab.net")
if mibBuilder.loadTexts:
    ntpSnmpMIB.setDescription("The Management Information Base for NTP time entities. Copyright (c) 2010 IETF Trust and the persons identified as authors of the code. All rights reserved. Redistribution and use in source and binary forms, with or without modification, is permitted pursuant to, and subject to the license terms contained in, the Simplified BSD License set forth in Section 4.c of the IETF Trust's Legal Provisions Relating to IETF Documents (http://trustee.ietf.org/license-info).")


# Types definitions


# TEXTUAL-CONVENTIONS



class NtpStratum(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16),
    )

    if mibBuilder.loadTexts:
        description = "The NTP stratum, with 16 representing no stratum."


class NtpDateTime(TextualConvention, OctetString):
    status = "current"
    displayHint = "4d:4d:4d.4d"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(16, 16),
    )

    if mibBuilder.loadTexts:
        description = "NTP date/time on the device, in 128-bit NTP date format. If time is not syncronized, this field shall be a zero-length string. This trusted certificate (TC) is not to be used for objects that are used to set the time of the node querying this object. NTP should be used for this -- or at least SNTP."
    if mibBuilder.loadTexts:
        reference = "RFC 5905, section 6"


# MIB Managed Objects in the order of their OIDs

_NtpEntNotifications_ObjectIdentity = ObjectIdentity
ntpEntNotifications = _NtpEntNotifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 197, 0)
)
_NtpSnmpMIBObjects_ObjectIdentity = ObjectIdentity
ntpSnmpMIBObjects = _NtpSnmpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 197, 1)
)
_NtpEntInfo_ObjectIdentity = ObjectIdentity
ntpEntInfo = _NtpEntInfo_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 197, 1, 1)
)
_NtpEntSoftwareName_Type = Utf8String
_NtpEntSoftwareName_Object = MibScalar
ntpEntSoftwareName = _NtpEntSoftwareName_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 1, 1),
    _NtpEntSoftwareName_Type()
)
ntpEntSoftwareName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntSoftwareName.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntSoftwareName.setDescription("The product name of the running NTP version, e.g., 'ntpd'.")
_NtpEntSoftwareVersion_Type = Utf8String
_NtpEntSoftwareVersion_Object = MibScalar
ntpEntSoftwareVersion = _NtpEntSoftwareVersion_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 1, 2),
    _NtpEntSoftwareVersion_Type()
)
ntpEntSoftwareVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntSoftwareVersion.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntSoftwareVersion.setDescription("The software version of the installed NTP implementation as a full version string, e.g., 'ntpd-4.2.0b@1.1433 ...'")
_NtpEntSoftwareVendor_Type = Utf8String
_NtpEntSoftwareVendor_Object = MibScalar
ntpEntSoftwareVendor = _NtpEntSoftwareVendor_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 1, 3),
    _NtpEntSoftwareVendor_Type()
)
ntpEntSoftwareVendor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntSoftwareVendor.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntSoftwareVendor.setDescription("The vendor/author of the installed NTP version.")
_NtpEntSystemType_Type = Utf8String
_NtpEntSystemType_Object = MibScalar
ntpEntSystemType = _NtpEntSystemType_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 1, 4),
    _NtpEntSystemType_Type()
)
ntpEntSystemType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntSystemType.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntSystemType.setDescription("General hardware/os platform information, e.g., 'Linux 2.6.12 / x86'.")
_NtpEntTimeResolution_Type = Unsigned32
_NtpEntTimeResolution_Object = MibScalar
ntpEntTimeResolution = _NtpEntTimeResolution_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 1, 5),
    _NtpEntTimeResolution_Type()
)
ntpEntTimeResolution.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntTimeResolution.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntTimeResolution.setDescription("The time resolution in integer format, where the resolution is represented as divisions of a second, e.g., a value of 1000 translates to 1.0 ms.")
_NtpEntTimePrecision_Type = Integer32
_NtpEntTimePrecision_Object = MibScalar
ntpEntTimePrecision = _NtpEntTimePrecision_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 1, 6),
    _NtpEntTimePrecision_Type()
)
ntpEntTimePrecision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntTimePrecision.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntTimePrecision.setDescription("The entity's precision in integer format, shows the precision. A value of -5 would mean 2^-5 = 31.25 ms.")
_NtpEntTimeDistance_Type = DisplayString
_NtpEntTimeDistance_Object = MibScalar
ntpEntTimeDistance = _NtpEntTimeDistance_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 1, 7),
    _NtpEntTimeDistance_Type()
)
ntpEntTimeDistance.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntTimeDistance.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntTimeDistance.setDescription("The distance from this NTP entity to the root time reference (stratum 0) source including the unit, e.g., '13.243 ms'.")
_NtpEntStatus_ObjectIdentity = ObjectIdentity
ntpEntStatus = _NtpEntStatus_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 197, 1, 2)
)


class _NtpEntStatusCurrentMode_Type(Integer32):
    """Custom type ntpEntStatusCurrentMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              99)
        )
    )
    namedValues = NamedValues(
        *(("notRunning", 1),
          ("notSynchronized", 2),
          ("noneConfigured", 3),
          ("syncToLocal", 4),
          ("syncToRefclock", 5),
          ("syncToRemoteServer", 6),
          ("unknown", 99))
    )


_NtpEntStatusCurrentMode_Type.__name__ = "Integer32"
_NtpEntStatusCurrentMode_Object = MibScalar
ntpEntStatusCurrentMode = _NtpEntStatusCurrentMode_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 2, 1),
    _NtpEntStatusCurrentMode_Type()
)
ntpEntStatusCurrentMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntStatusCurrentMode.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntStatusCurrentMode.setDescription("The current mode of the NTP. The definition of each possible value is: notRunning(1) - NTP is not running. notSynchronized(2) - NTP is not synchronized to any time source (stratum = 16). noneConfigured(3) - NTP is not synchronized and does not have a reference configured (stratum = 16). syncToLocal(4) - NTP is distributing time based on its local clock (degraded accuracy and/or reliability). syncToRefclock(5) - NTP is synchronized to a local hardware refclock (e.g., GPS). syncToRemoteServer(6) - NTP is synchronized to a remote NTP server ('upstream' server). unknown(99) - The state of NTP is unknown.")
_NtpEntStatusStratum_Type = NtpStratum
_NtpEntStatusStratum_Object = MibScalar
ntpEntStatusStratum = _NtpEntStatusStratum_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 2, 2),
    _NtpEntStatusStratum_Type()
)
ntpEntStatusStratum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntStatusStratum.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntStatusStratum.setDescription("The NTP entity's own stratum value. Should be a stratum of syspeer + 1 (or 16 if no syspeer).")


class _NtpEntStatusActiveRefSourceId_Type(Unsigned32):
    """Custom type ntpEntStatusActiveRefSourceId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 99999),
    )


_NtpEntStatusActiveRefSourceId_Type.__name__ = "Unsigned32"
_NtpEntStatusActiveRefSourceId_Object = MibScalar
ntpEntStatusActiveRefSourceId = _NtpEntStatusActiveRefSourceId_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 2, 3),
    _NtpEntStatusActiveRefSourceId_Type()
)
ntpEntStatusActiveRefSourceId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntStatusActiveRefSourceId.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntStatusActiveRefSourceId.setDescription("The association ID of the current syspeer.")
_NtpEntStatusActiveRefSourceName_Type = Utf8String
_NtpEntStatusActiveRefSourceName_Object = MibScalar
ntpEntStatusActiveRefSourceName = _NtpEntStatusActiveRefSourceName_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 2, 4),
    _NtpEntStatusActiveRefSourceName_Type()
)
ntpEntStatusActiveRefSourceName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntStatusActiveRefSourceName.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntStatusActiveRefSourceName.setDescription("The hostname/descriptive name of the current reference source selected as syspeer, e.g., 'ntp1.ptb.de' or 'GPS' or 'DCFi', ...")
_NtpEntStatusActiveOffset_Type = DisplayString
_NtpEntStatusActiveOffset_Object = MibScalar
ntpEntStatusActiveOffset = _NtpEntStatusActiveOffset_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 2, 5),
    _NtpEntStatusActiveOffset_Type()
)
ntpEntStatusActiveOffset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntStatusActiveOffset.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntStatusActiveOffset.setDescription("The time offset to the current selected reference time source as a string including unit, e.g., '0.032 ms' or '1.232 s'.")


class _NtpEntStatusNumberOfRefSources_Type(Unsigned32):
    """Custom type ntpEntStatusNumberOfRefSources based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 99),
    )


_NtpEntStatusNumberOfRefSources_Type.__name__ = "Unsigned32"
_NtpEntStatusNumberOfRefSources_Object = MibScalar
ntpEntStatusNumberOfRefSources = _NtpEntStatusNumberOfRefSources_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 2, 6),
    _NtpEntStatusNumberOfRefSources_Type()
)
ntpEntStatusNumberOfRefSources.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntStatusNumberOfRefSources.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntStatusNumberOfRefSources.setDescription("The number of reference sources configured for NTP.")
_NtpEntStatusDispersion_Type = DisplayString
_NtpEntStatusDispersion_Object = MibScalar
ntpEntStatusDispersion = _NtpEntStatusDispersion_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 2, 7),
    _NtpEntStatusDispersion_Type()
)
ntpEntStatusDispersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntStatusDispersion.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntStatusDispersion.setDescription("The root dispersion of the running NTP entity, e.g., '6.927'.")
_NtpEntStatusEntityUptime_Type = TimeTicks
_NtpEntStatusEntityUptime_Object = MibScalar
ntpEntStatusEntityUptime = _NtpEntStatusEntityUptime_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 2, 8),
    _NtpEntStatusEntityUptime_Type()
)
ntpEntStatusEntityUptime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntStatusEntityUptime.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntStatusEntityUptime.setDescription("The uptime of the NTP entity, (i.e., the time since ntpd was (re-)initialized not sysUptime!). The time is represented in hundreds of seconds since Jan 1, 1970 (00:00:00.000) UTC.")
_NtpEntStatusDateTime_Type = NtpDateTime
_NtpEntStatusDateTime_Object = MibScalar
ntpEntStatusDateTime = _NtpEntStatusDateTime_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 2, 9),
    _NtpEntStatusDateTime_Type()
)
ntpEntStatusDateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntStatusDateTime.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntStatusDateTime.setReference("RFC 5905, section 6")
if mibBuilder.loadTexts:
    ntpEntStatusDateTime.setDescription("The current NTP date/time on the device, in 128-bit NTP date format. If time is not syncronized, this field shall be a zero-length string. This object can be used to timestamp events on this node and allow a management station to correlate different time objects. For example, a management station could query this object and sysUpTime in the same operation to be able to relate sysUpTime to NTP time. This object is not to be used to set the time of the node querying this object. NTP should be used for this -- or at least SNTP.")
_NtpEntStatusLeapSecond_Type = NtpDateTime
_NtpEntStatusLeapSecond_Object = MibScalar
ntpEntStatusLeapSecond = _NtpEntStatusLeapSecond_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 2, 10),
    _NtpEntStatusLeapSecond_Type()
)
ntpEntStatusLeapSecond.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntStatusLeapSecond.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntStatusLeapSecond.setDescription("Date the next known leap second will occur. If there is no leap second announced, then this object should be 0.")


class _NtpEntStatusLeapSecDirection_Type(Integer32):
    """Custom type ntpEntStatusLeapSecDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 1),
    )


_NtpEntStatusLeapSecDirection_Type.__name__ = "Integer32"
_NtpEntStatusLeapSecDirection_Object = MibScalar
ntpEntStatusLeapSecDirection = _NtpEntStatusLeapSecDirection_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 2, 11),
    _NtpEntStatusLeapSecDirection_Type()
)
ntpEntStatusLeapSecDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntStatusLeapSecDirection.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntStatusLeapSecDirection.setDescription("Direction of next known leap second. If there is no leap second announced, then this object should be 0.")
_NtpEntStatusInPkts_Type = Counter32
_NtpEntStatusInPkts_Object = MibScalar
ntpEntStatusInPkts = _NtpEntStatusInPkts_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 2, 12),
    _NtpEntStatusInPkts_Type()
)
ntpEntStatusInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntStatusInPkts.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntStatusInPkts.setUnits("packets")
if mibBuilder.loadTexts:
    ntpEntStatusInPkts.setDescription("The total number of NTP messages delivered to the NTP entity from the transport service. Discountinuities in the value of this counter can occur upon cold start or reinitialization of the NTP entity, the management system and at other times as indicated by discontinuities in the value of sysUpTime.")
_NtpEntStatusOutPkts_Type = Counter32
_NtpEntStatusOutPkts_Object = MibScalar
ntpEntStatusOutPkts = _NtpEntStatusOutPkts_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 2, 13),
    _NtpEntStatusOutPkts_Type()
)
ntpEntStatusOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntStatusOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntStatusOutPkts.setUnits("packets")
if mibBuilder.loadTexts:
    ntpEntStatusOutPkts.setDescription("The total number of NTP messages delivered to the transport service by this NTP entity. Discountinuities in the value of this counter can occur upon cold start or reinitialization of the NTP entity, the management system and at other times as indicated by discontinuities in the value of sysUpTime.")
_NtpEntStatusBadVersion_Type = Counter32
_NtpEntStatusBadVersion_Object = MibScalar
ntpEntStatusBadVersion = _NtpEntStatusBadVersion_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 2, 14),
    _NtpEntStatusBadVersion_Type()
)
ntpEntStatusBadVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntStatusBadVersion.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntStatusBadVersion.setUnits("packets")
if mibBuilder.loadTexts:
    ntpEntStatusBadVersion.setDescription("The total number of NTP messages that were delivered to this NTP entity and were for an unsupported NTP version. Discountinuities in the value of this counter can occur upon cold start or reinitialization of the NTP entity, the management system and at other times as indicated by discontinuities in the value of sysUpTime.")
_NtpEntStatusProtocolError_Type = Counter32
_NtpEntStatusProtocolError_Object = MibScalar
ntpEntStatusProtocolError = _NtpEntStatusProtocolError_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 2, 15),
    _NtpEntStatusProtocolError_Type()
)
ntpEntStatusProtocolError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntStatusProtocolError.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntStatusProtocolError.setUnits("packets")
if mibBuilder.loadTexts:
    ntpEntStatusProtocolError.setDescription("The total number of NTP messages that were delivered to this NTP entity and this entity was not able to process due to an NTP protocol error. Discountinuities in the value of this counter can occur upon cold start or reinitialization of the NTP entity, the management system and at other times as indicated by discontinuities in the value of sysUpTime.")
_NtpEntStatusNotifications_Type = Counter32
_NtpEntStatusNotifications_Object = MibScalar
ntpEntStatusNotifications = _NtpEntStatusNotifications_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 2, 16),
    _NtpEntStatusNotifications_Type()
)
ntpEntStatusNotifications.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntStatusNotifications.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntStatusNotifications.setUnits("notifications")
if mibBuilder.loadTexts:
    ntpEntStatusNotifications.setDescription("The total number of SNMP notifications that this NTP entity has generated. Discountinuities in the value of this counter can occur upon cold start or reinitialization of the NTP entity, the management system and at other times as indicated by discontinuities in the value of sysUpTime.")
_NtpEntStatPktModeTable_Object = MibTable
ntpEntStatPktModeTable = _NtpEntStatPktModeTable_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 2, 17)
)
if mibBuilder.loadTexts:
    ntpEntStatPktModeTable.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntStatPktModeTable.setDescription("The number of packets sent and received by packet mode. One entry per packet mode.")
_NtpEntStatPktModeEntry_Object = MibTableRow
ntpEntStatPktModeEntry = _NtpEntStatPktModeEntry_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 2, 17, 1)
)
ntpEntStatPktModeEntry.setIndexNames(
    (0, "NTPv4-MIB", "ntpEntStatPktMode"),
)
if mibBuilder.loadTexts:
    ntpEntStatPktModeEntry.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntStatPktModeEntry.setDescription("A statistical record of the number of packets sent and received for each packet mode.")


class _NtpEntStatPktMode_Type(Integer32):
    """Custom type ntpEntStatPktMode based on Integer32"""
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
        *(("symetricactive", 1),
          ("symetricpassive", 2),
          ("client", 3),
          ("server", 4),
          ("broadcastserver", 5),
          ("broadcastclient", 6))
    )


_NtpEntStatPktMode_Type.__name__ = "Integer32"
_NtpEntStatPktMode_Object = MibTableColumn
ntpEntStatPktMode = _NtpEntStatPktMode_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 2, 17, 1, 1),
    _NtpEntStatPktMode_Type()
)
ntpEntStatPktMode.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ntpEntStatPktMode.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntStatPktMode.setDescription("The NTP packet mode.")
_NtpEntStatPktSent_Type = Counter32
_NtpEntStatPktSent_Object = MibTableColumn
ntpEntStatPktSent = _NtpEntStatPktSent_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 2, 17, 1, 2),
    _NtpEntStatPktSent_Type()
)
ntpEntStatPktSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntStatPktSent.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntStatPktSent.setUnits("packets")
if mibBuilder.loadTexts:
    ntpEntStatPktSent.setDescription("The number of NTP packets sent with this packet mode. Discountinuities in the value of this counter can occur upon cold start or reinitialization of the NTP entity, the management system and at other times as indicated by discontinuities in the value of sysUpTime.")
_NtpEntStatPktReceived_Type = Counter32
_NtpEntStatPktReceived_Object = MibTableColumn
ntpEntStatPktReceived = _NtpEntStatPktReceived_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 2, 17, 1, 3),
    _NtpEntStatPktReceived_Type()
)
ntpEntStatPktReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpEntStatPktReceived.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntStatPktReceived.setUnits("packets")
if mibBuilder.loadTexts:
    ntpEntStatPktReceived.setDescription("The number of NTP packets received with this packet mode. Discountinuities in the value of this counter can occur upon cold start or reinitialization of the NTP entity, the management system and at other times as indicated by discontinuities in the value of sysUpTime.")
_NtpAssociation_ObjectIdentity = ObjectIdentity
ntpAssociation = _NtpAssociation_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 197, 1, 3)
)
_NtpAssociationTable_Object = MibTable
ntpAssociationTable = _NtpAssociationTable_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ntpAssociationTable.setStatus("current")
if mibBuilder.loadTexts:
    ntpAssociationTable.setDescription("The table of currently mobilized associations.")
_NtpAssociationEntry_Object = MibTableRow
ntpAssociationEntry = _NtpAssociationEntry_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 3, 1, 1)
)
ntpAssociationEntry.setIndexNames(
    (0, "NTPv4-MIB", "ntpAssocId"),
)
if mibBuilder.loadTexts:
    ntpAssociationEntry.setStatus("current")
if mibBuilder.loadTexts:
    ntpAssociationEntry.setDescription("The table entry of currently mobilized associations.")


class _NtpAssocId_Type(Unsigned32):
    """Custom type ntpAssocId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 99999),
    )


_NtpAssocId_Type.__name__ = "Unsigned32"
_NtpAssocId_Object = MibTableColumn
ntpAssocId = _NtpAssocId_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 3, 1, 1, 1),
    _NtpAssocId_Type()
)
ntpAssocId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ntpAssocId.setStatus("current")
if mibBuilder.loadTexts:
    ntpAssocId.setDescription("The association ID. This is an internal, unique ID.")
_NtpAssocName_Type = Utf8String
_NtpAssocName_Object = MibTableColumn
ntpAssocName = _NtpAssocName_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 3, 1, 1, 2),
    _NtpAssocName_Type()
)
ntpAssocName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpAssocName.setStatus("current")
if mibBuilder.loadTexts:
    ntpAssocName.setDescription("The hostname or other descriptive name for the association.")
_NtpAssocRefId_Type = DisplayString
_NtpAssocRefId_Object = MibTableColumn
ntpAssocRefId = _NtpAssocRefId_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 3, 1, 1, 3),
    _NtpAssocRefId_Type()
)
ntpAssocRefId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpAssocRefId.setStatus("current")
if mibBuilder.loadTexts:
    ntpAssocRefId.setDescription("The refclock driver ID, if available.")
_NtpAssocAddressType_Type = InetAddressType
_NtpAssocAddressType_Object = MibTableColumn
ntpAssocAddressType = _NtpAssocAddressType_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 3, 1, 1, 4),
    _NtpAssocAddressType_Type()
)
ntpAssocAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpAssocAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ntpAssocAddressType.setDescription("The type of address of the association. Can be either IPv4 or IPv6 (both with or without zone index) and contains the type of address for unicast, multicast, and broadcast associations.")


class _NtpAssocAddress_Type(InetAddress):
    """Custom type ntpAssocAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(8, 8),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(20, 20),
    )


_NtpAssocAddress_Type.__name__ = "InetAddress"
_NtpAssocAddress_Object = MibTableColumn
ntpAssocAddress = _NtpAssocAddress_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 3, 1, 1, 5),
    _NtpAssocAddress_Type()
)
ntpAssocAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpAssocAddress.setStatus("current")
if mibBuilder.loadTexts:
    ntpAssocAddress.setDescription("The IP address (IPv4 or IPv6, with or without zone index) of the association. The type and size depends on the ntpAssocAddressType object. Represents the IP address of a uni/multi/broadcast association.")
_NtpAssocOffset_Type = DisplayString
_NtpAssocOffset_Object = MibTableColumn
ntpAssocOffset = _NtpAssocOffset_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 3, 1, 1, 6),
    _NtpAssocOffset_Type()
)
ntpAssocOffset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpAssocOffset.setStatus("current")
if mibBuilder.loadTexts:
    ntpAssocOffset.setDescription("The time offset to the association as a string.")
_NtpAssocStratum_Type = NtpStratum
_NtpAssocStratum_Object = MibTableColumn
ntpAssocStratum = _NtpAssocStratum_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 3, 1, 1, 7),
    _NtpAssocStratum_Type()
)
ntpAssocStratum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpAssocStratum.setStatus("current")
if mibBuilder.loadTexts:
    ntpAssocStratum.setDescription("The association stratum value.")
_NtpAssocStatusJitter_Type = DisplayString
_NtpAssocStatusJitter_Object = MibTableColumn
ntpAssocStatusJitter = _NtpAssocStatusJitter_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 3, 1, 1, 8),
    _NtpAssocStatusJitter_Type()
)
ntpAssocStatusJitter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpAssocStatusJitter.setStatus("current")
if mibBuilder.loadTexts:
    ntpAssocStatusJitter.setDescription("The jitter in milliseconds as a string.")
_NtpAssocStatusDelay_Type = DisplayString
_NtpAssocStatusDelay_Object = MibTableColumn
ntpAssocStatusDelay = _NtpAssocStatusDelay_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 3, 1, 1, 9),
    _NtpAssocStatusDelay_Type()
)
ntpAssocStatusDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpAssocStatusDelay.setStatus("current")
if mibBuilder.loadTexts:
    ntpAssocStatusDelay.setDescription("The network delay in milliseconds as a string.")
_NtpAssocStatusDispersion_Type = DisplayString
_NtpAssocStatusDispersion_Object = MibTableColumn
ntpAssocStatusDispersion = _NtpAssocStatusDispersion_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 3, 1, 1, 10),
    _NtpAssocStatusDispersion_Type()
)
ntpAssocStatusDispersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpAssocStatusDispersion.setStatus("current")
if mibBuilder.loadTexts:
    ntpAssocStatusDispersion.setDescription("The root dispersion of the association.")
_NtpAssociationStatisticsTable_Object = MibTable
ntpAssociationStatisticsTable = _NtpAssociationStatisticsTable_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 3, 2)
)
if mibBuilder.loadTexts:
    ntpAssociationStatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    ntpAssociationStatisticsTable.setDescription("The table of statistics for current associations.")
_NtpAssociationStatisticsEntry_Object = MibTableRow
ntpAssociationStatisticsEntry = _NtpAssociationStatisticsEntry_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 3, 2, 1)
)
ntpAssociationStatisticsEntry.setIndexNames(
    (0, "NTPv4-MIB", "ntpAssocId"),
)
if mibBuilder.loadTexts:
    ntpAssociationStatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    ntpAssociationStatisticsEntry.setDescription("The table entry of statistics for current associations.")
_NtpAssocStatInPkts_Type = Counter32
_NtpAssocStatInPkts_Object = MibTableColumn
ntpAssocStatInPkts = _NtpAssocStatInPkts_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 3, 2, 1, 1),
    _NtpAssocStatInPkts_Type()
)
ntpAssocStatInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpAssocStatInPkts.setStatus("current")
if mibBuilder.loadTexts:
    ntpAssocStatInPkts.setUnits("packets")
if mibBuilder.loadTexts:
    ntpAssocStatInPkts.setDescription("The total number of NTP messages delivered to the NTP entity from this association. Discountinuities in the value of this counter can occur upon cold start or reinitialization of the NTP entity, the management system and at other times as indicated by discontinuities in the value of sysUpTime.")
_NtpAssocStatOutPkts_Type = Counter32
_NtpAssocStatOutPkts_Object = MibTableColumn
ntpAssocStatOutPkts = _NtpAssocStatOutPkts_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 3, 2, 1, 2),
    _NtpAssocStatOutPkts_Type()
)
ntpAssocStatOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpAssocStatOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    ntpAssocStatOutPkts.setUnits("packets")
if mibBuilder.loadTexts:
    ntpAssocStatOutPkts.setDescription("The total number of NTP messages delivered to the transport service by this NTP entity for this association. Discountinuities in the value of this counter can occur upon cold start or reinitialization of the NTP entity, the management system and at other times as indicated by discontinuities in the value of sysUpTime.")
_NtpAssocStatProtocolError_Type = Counter32
_NtpAssocStatProtocolError_Object = MibTableColumn
ntpAssocStatProtocolError = _NtpAssocStatProtocolError_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 3, 2, 1, 3),
    _NtpAssocStatProtocolError_Type()
)
ntpAssocStatProtocolError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ntpAssocStatProtocolError.setStatus("current")
if mibBuilder.loadTexts:
    ntpAssocStatProtocolError.setUnits("packets")
if mibBuilder.loadTexts:
    ntpAssocStatProtocolError.setDescription("The total number of NTP messages that were delivered to this NTP entity from this association and this entity was not able to process due to an NTP protocol error. Discountinuities in the value of this counter can occur upon cold start or reinitialization of the NTP entity, the management system and at other times as indicated by discontinuities in the value of sysUpTime.")
_NtpEntControl_ObjectIdentity = ObjectIdentity
ntpEntControl = _NtpEntControl_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 197, 1, 4)
)


class _NtpEntHeartbeatInterval_Type(Unsigned32):
    """Custom type ntpEntHeartbeatInterval based on Unsigned32"""
    defaultValue = 60


_NtpEntHeartbeatInterval_Type.__name__ = "Unsigned32"
_NtpEntHeartbeatInterval_Object = MibScalar
ntpEntHeartbeatInterval = _NtpEntHeartbeatInterval_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 4, 1),
    _NtpEntHeartbeatInterval_Type()
)
ntpEntHeartbeatInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ntpEntHeartbeatInterval.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntHeartbeatInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ntpEntHeartbeatInterval.setDescription("The interval at which the ntpEntNotifHeartbeat notification should be sent, in seconds. If set to 0 and the entNotifHeartbeat bit in ntpEntNotifBits is 1, then ntpEntNotifHeartbeat is sent once. This value is stored persistently and will be restored to its last set value upon cold start or restart.")


class _NtpEntNotifBits_Type(Bits):
    """Custom type ntpEntNotifBits based on Bits"""
    namedValues = NamedValues(
        *(("notUsed", 0),
          ("entNotifModeChange", 1),
          ("entNotifStratumChange", 2),
          ("entNotifSyspeerChanged", 3),
          ("entNotifAddAssociation", 4),
          ("entNotifRemoveAssociation", 5),
          ("entNotifConfigChanged", 6),
          ("entNotifLeapSecondAnnounced", 7),
          ("entNotifHeartbeat", 8))
    )

_NtpEntNotifBits_Type.__name__ = "Bits"
_NtpEntNotifBits_Object = MibScalar
ntpEntNotifBits = _NtpEntNotifBits_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 4, 2),
    _NtpEntNotifBits_Type()
)
ntpEntNotifBits.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ntpEntNotifBits.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntNotifBits.setDescription("A bit for each notification. A 1 for a particular bit enables that particular notification, a 0 disables it. This value is stored persistently and will be restored to its last set value upon cold start or restart.")
_NtpEntNotifObjects_ObjectIdentity = ObjectIdentity
ntpEntNotifObjects = _NtpEntNotifObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 197, 1, 5)
)


class _NtpEntNotifMessage_Type(Utf8String):
    """Custom type ntpEntNotifMessage based on Utf8String"""
    defaultValue = OctetString("no event")


_NtpEntNotifMessage_Type.__name__ = "Utf8String"
_NtpEntNotifMessage_Object = MibScalar
ntpEntNotifMessage = _NtpEntNotifMessage_Object(
    (1, 3, 6, 1, 2, 1, 197, 1, 5, 1),
    _NtpEntNotifMessage_Type()
)
ntpEntNotifMessage.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ntpEntNotifMessage.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntNotifMessage.setDescription("Used as a payload object for all notifications. Holds a cleartext event message.")
_NtpEntConformance_ObjectIdentity = ObjectIdentity
ntpEntConformance = _NtpEntConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 197, 2)
)
_NtpEntCompliances_ObjectIdentity = ObjectIdentity
ntpEntCompliances = _NtpEntCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 197, 2, 1)
)
_NtpEntGroups_ObjectIdentity = ObjectIdentity
ntpEntGroups = _NtpEntGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 197, 2, 2)
)

# Managed Objects groups

ntpEntObjectsGroup1 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 197, 2, 2, 1)
)
ntpEntObjectsGroup1.setObjects(
      *(("NTPv4-MIB", "ntpEntSoftwareName"),
        ("NTPv4-MIB", "ntpEntSoftwareVersion"),
        ("NTPv4-MIB", "ntpEntSoftwareVendor"),
        ("NTPv4-MIB", "ntpEntSystemType"),
        ("NTPv4-MIB", "ntpEntStatusEntityUptime"),
        ("NTPv4-MIB", "ntpEntStatusDateTime"),
        ("NTPv4-MIB", "ntpAssocName"),
        ("NTPv4-MIB", "ntpAssocRefId"),
        ("NTPv4-MIB", "ntpAssocAddressType"),
        ("NTPv4-MIB", "ntpAssocAddress"))
)
if mibBuilder.loadTexts:
    ntpEntObjectsGroup1.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntObjectsGroup1.setDescription("A collection of objects for the NTP MIB.")

ntpEntObjectsGroup2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 197, 2, 2, 2)
)
ntpEntObjectsGroup2.setObjects(
      *(("NTPv4-MIB", "ntpEntTimeResolution"),
        ("NTPv4-MIB", "ntpEntTimePrecision"),
        ("NTPv4-MIB", "ntpEntTimeDistance"),
        ("NTPv4-MIB", "ntpEntStatusCurrentMode"),
        ("NTPv4-MIB", "ntpEntStatusStratum"),
        ("NTPv4-MIB", "ntpEntStatusActiveRefSourceId"),
        ("NTPv4-MIB", "ntpEntStatusActiveRefSourceName"),
        ("NTPv4-MIB", "ntpEntStatusActiveOffset"),
        ("NTPv4-MIB", "ntpEntStatusNumberOfRefSources"),
        ("NTPv4-MIB", "ntpEntStatusDispersion"),
        ("NTPv4-MIB", "ntpEntStatusLeapSecond"),
        ("NTPv4-MIB", "ntpEntStatusLeapSecDirection"),
        ("NTPv4-MIB", "ntpEntStatusInPkts"),
        ("NTPv4-MIB", "ntpEntStatusOutPkts"),
        ("NTPv4-MIB", "ntpEntStatusBadVersion"),
        ("NTPv4-MIB", "ntpEntStatusProtocolError"),
        ("NTPv4-MIB", "ntpEntStatusNotifications"),
        ("NTPv4-MIB", "ntpEntStatPktSent"),
        ("NTPv4-MIB", "ntpEntStatPktReceived"),
        ("NTPv4-MIB", "ntpAssocOffset"),
        ("NTPv4-MIB", "ntpAssocStratum"),
        ("NTPv4-MIB", "ntpAssocStatusJitter"),
        ("NTPv4-MIB", "ntpAssocStatusDelay"),
        ("NTPv4-MIB", "ntpAssocStatusDispersion"),
        ("NTPv4-MIB", "ntpAssocStatInPkts"),
        ("NTPv4-MIB", "ntpAssocStatOutPkts"),
        ("NTPv4-MIB", "ntpAssocStatProtocolError"),
        ("NTPv4-MIB", "ntpEntHeartbeatInterval"),
        ("NTPv4-MIB", "ntpEntNotifBits"),
        ("NTPv4-MIB", "ntpEntNotifMessage"))
)
if mibBuilder.loadTexts:
    ntpEntObjectsGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ntpEntObjectsGroup2.setDescription("A collection of objects for the NTP MIB.")


# Notification objects

ntpEntNotifModeChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 197, 0, 1)
)
ntpEntNotifModeChange.setObjects(
    ("NTPv4-MIB", "ntpEntStatusCurrentMode")
)
if mibBuilder.loadTexts:
    ntpEntNotifModeChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ntpEntNotifModeChange.setDescription("The notification to be sent when the NTP entity changes mode, including starting and stopping (if possible).")

ntpEntNotifStratumChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 197, 0, 2)
)
ntpEntNotifStratumChange.setObjects(
      *(("NTPv4-MIB", "ntpEntStatusDateTime"),
        ("NTPv4-MIB", "ntpEntStatusStratum"),
        ("NTPv4-MIB", "ntpEntNotifMessage"))
)
if mibBuilder.loadTexts:
    ntpEntNotifStratumChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ntpEntNotifStratumChange.setDescription("The notification to be sent when stratum level of NTP changes.")

ntpEntNotifSyspeerChanged = NotificationType(
    (1, 3, 6, 1, 2, 1, 197, 0, 3)
)
ntpEntNotifSyspeerChanged.setObjects(
      *(("NTPv4-MIB", "ntpEntStatusDateTime"),
        ("NTPv4-MIB", "ntpEntStatusActiveRefSourceId"),
        ("NTPv4-MIB", "ntpEntNotifMessage"))
)
if mibBuilder.loadTexts:
    ntpEntNotifSyspeerChanged.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ntpEntNotifSyspeerChanged.setDescription("The notification to be sent when a (new) syspeer has been selected.")

ntpEntNotifAddAssociation = NotificationType(
    (1, 3, 6, 1, 2, 1, 197, 0, 4)
)
ntpEntNotifAddAssociation.setObjects(
      *(("NTPv4-MIB", "ntpEntStatusDateTime"),
        ("NTPv4-MIB", "ntpAssocName"),
        ("NTPv4-MIB", "ntpEntNotifMessage"))
)
if mibBuilder.loadTexts:
    ntpEntNotifAddAssociation.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ntpEntNotifAddAssociation.setDescription("The notification to be sent when a new association is mobilized.")

ntpEntNotifRemoveAssociation = NotificationType(
    (1, 3, 6, 1, 2, 1, 197, 0, 5)
)
ntpEntNotifRemoveAssociation.setObjects(
      *(("NTPv4-MIB", "ntpEntStatusDateTime"),
        ("NTPv4-MIB", "ntpAssocName"),
        ("NTPv4-MIB", "ntpEntNotifMessage"))
)
if mibBuilder.loadTexts:
    ntpEntNotifRemoveAssociation.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ntpEntNotifRemoveAssociation.setDescription("The notification to be sent when an association is demobilized.")

ntpEntNotifConfigChanged = NotificationType(
    (1, 3, 6, 1, 2, 1, 197, 0, 6)
)
ntpEntNotifConfigChanged.setObjects(
      *(("NTPv4-MIB", "ntpEntStatusDateTime"),
        ("NTPv4-MIB", "ntpEntNotifMessage"))
)
if mibBuilder.loadTexts:
    ntpEntNotifConfigChanged.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ntpEntNotifConfigChanged.setDescription("The notification to be sent when the NTP configuration has changed, e.g., when the system connected to the Internet and was assigned a new IP address by the ISPs DHCP server.")

ntpEntNotifLeapSecondAnnounced = NotificationType(
    (1, 3, 6, 1, 2, 1, 197, 0, 7)
)
ntpEntNotifLeapSecondAnnounced.setObjects(
      *(("NTPv4-MIB", "ntpEntStatusDateTime"),
        ("NTPv4-MIB", "ntpEntNotifMessage"))
)
if mibBuilder.loadTexts:
    ntpEntNotifLeapSecondAnnounced.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ntpEntNotifLeapSecondAnnounced.setDescription("The notification to be sent when a leap second has been announced.")

ntpEntNotifHeartbeat = NotificationType(
    (1, 3, 6, 1, 2, 1, 197, 0, 8)
)
ntpEntNotifHeartbeat.setObjects(
      *(("NTPv4-MIB", "ntpEntStatusDateTime"),
        ("NTPv4-MIB", "ntpEntStatusCurrentMode"),
        ("NTPv4-MIB", "ntpEntHeartbeatInterval"),
        ("NTPv4-MIB", "ntpEntNotifMessage"))
)
if mibBuilder.loadTexts:
    ntpEntNotifHeartbeat.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ntpEntNotifHeartbeat.setDescription("The notification to be sent periodically (as defined by ntpEntHeartbeatInterval) to indicate that the NTP entity is still alive.")


# Notifications groups

ntpEntNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 197, 2, 2, 3)
)
ntpEntNotifGroup.setObjects(
      *(("NTPv4-MIB", "ntpEntNotifModeChange"),
        ("NTPv4-MIB", "ntpEntNotifStratumChange"),
        ("NTPv4-MIB", "ntpEntNotifSyspeerChanged"),
        ("NTPv4-MIB", "ntpEntNotifAddAssociation"),
        ("NTPv4-MIB", "ntpEntNotifRemoveAssociation"),
        ("NTPv4-MIB", "ntpEntNotifConfigChanged"),
        ("NTPv4-MIB", "ntpEntNotifLeapSecondAnnounced"),
        ("NTPv4-MIB", "ntpEntNotifHeartbeat"))
)
if mibBuilder.loadTexts:
    ntpEntNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ntpEntNotifGroup.setDescription("A collection of notifications for the NTP MIB")


# Agent capabilities


# Module compliance

ntpEntNTPCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 197, 2, 1, 1)
)
ntpEntNTPCompliance.setObjects(
    ("NTPv4-MIB", "ntpEntObjectsGroup1")
)
if mibBuilder.loadTexts:
    ntpEntNTPCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ntpEntNTPCompliance.setDescription("The compliance statement for SNMP entities that use NTP and implement the NTP MIB.")

ntpEntSNTPCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 197, 2, 1, 2)
)
ntpEntSNTPCompliance.setObjects(
      *(("NTPv4-MIB", "ntpEntObjectsGroup1"),
        ("NTPv4-MIB", "ntpEntObjectsGroup2"),
        ("NTPv4-MIB", "ntpEntNotifGroup"))
)
if mibBuilder.loadTexts:
    ntpEntSNTPCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ntpEntSNTPCompliance.setDescription("The compliance statement for SNMP entities that use SNTP and implement the NTP MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "NTPv4-MIB",
    **{"NtpStratum": NtpStratum,
       "NtpDateTime": NtpDateTime,
       "ntpSnmpMIB": ntpSnmpMIB,
       "ntpEntNotifications": ntpEntNotifications,
       "ntpEntNotifModeChange": ntpEntNotifModeChange,
       "ntpEntNotifStratumChange": ntpEntNotifStratumChange,
       "ntpEntNotifSyspeerChanged": ntpEntNotifSyspeerChanged,
       "ntpEntNotifAddAssociation": ntpEntNotifAddAssociation,
       "ntpEntNotifRemoveAssociation": ntpEntNotifRemoveAssociation,
       "ntpEntNotifConfigChanged": ntpEntNotifConfigChanged,
       "ntpEntNotifLeapSecondAnnounced": ntpEntNotifLeapSecondAnnounced,
       "ntpEntNotifHeartbeat": ntpEntNotifHeartbeat,
       "ntpSnmpMIBObjects": ntpSnmpMIBObjects,
       "ntpEntInfo": ntpEntInfo,
       "ntpEntSoftwareName": ntpEntSoftwareName,
       "ntpEntSoftwareVersion": ntpEntSoftwareVersion,
       "ntpEntSoftwareVendor": ntpEntSoftwareVendor,
       "ntpEntSystemType": ntpEntSystemType,
       "ntpEntTimeResolution": ntpEntTimeResolution,
       "ntpEntTimePrecision": ntpEntTimePrecision,
       "ntpEntTimeDistance": ntpEntTimeDistance,
       "ntpEntStatus": ntpEntStatus,
       "ntpEntStatusCurrentMode": ntpEntStatusCurrentMode,
       "ntpEntStatusStratum": ntpEntStatusStratum,
       "ntpEntStatusActiveRefSourceId": ntpEntStatusActiveRefSourceId,
       "ntpEntStatusActiveRefSourceName": ntpEntStatusActiveRefSourceName,
       "ntpEntStatusActiveOffset": ntpEntStatusActiveOffset,
       "ntpEntStatusNumberOfRefSources": ntpEntStatusNumberOfRefSources,
       "ntpEntStatusDispersion": ntpEntStatusDispersion,
       "ntpEntStatusEntityUptime": ntpEntStatusEntityUptime,
       "ntpEntStatusDateTime": ntpEntStatusDateTime,
       "ntpEntStatusLeapSecond": ntpEntStatusLeapSecond,
       "ntpEntStatusLeapSecDirection": ntpEntStatusLeapSecDirection,
       "ntpEntStatusInPkts": ntpEntStatusInPkts,
       "ntpEntStatusOutPkts": ntpEntStatusOutPkts,
       "ntpEntStatusBadVersion": ntpEntStatusBadVersion,
       "ntpEntStatusProtocolError": ntpEntStatusProtocolError,
       "ntpEntStatusNotifications": ntpEntStatusNotifications,
       "ntpEntStatPktModeTable": ntpEntStatPktModeTable,
       "ntpEntStatPktModeEntry": ntpEntStatPktModeEntry,
       "ntpEntStatPktMode": ntpEntStatPktMode,
       "ntpEntStatPktSent": ntpEntStatPktSent,
       "ntpEntStatPktReceived": ntpEntStatPktReceived,
       "ntpAssociation": ntpAssociation,
       "ntpAssociationTable": ntpAssociationTable,
       "ntpAssociationEntry": ntpAssociationEntry,
       "ntpAssocId": ntpAssocId,
       "ntpAssocName": ntpAssocName,
       "ntpAssocRefId": ntpAssocRefId,
       "ntpAssocAddressType": ntpAssocAddressType,
       "ntpAssocAddress": ntpAssocAddress,
       "ntpAssocOffset": ntpAssocOffset,
       "ntpAssocStratum": ntpAssocStratum,
       "ntpAssocStatusJitter": ntpAssocStatusJitter,
       "ntpAssocStatusDelay": ntpAssocStatusDelay,
       "ntpAssocStatusDispersion": ntpAssocStatusDispersion,
       "ntpAssociationStatisticsTable": ntpAssociationStatisticsTable,
       "ntpAssociationStatisticsEntry": ntpAssociationStatisticsEntry,
       "ntpAssocStatInPkts": ntpAssocStatInPkts,
       "ntpAssocStatOutPkts": ntpAssocStatOutPkts,
       "ntpAssocStatProtocolError": ntpAssocStatProtocolError,
       "ntpEntControl": ntpEntControl,
       "ntpEntHeartbeatInterval": ntpEntHeartbeatInterval,
       "ntpEntNotifBits": ntpEntNotifBits,
       "ntpEntNotifObjects": ntpEntNotifObjects,
       "ntpEntNotifMessage": ntpEntNotifMessage,
       "ntpEntConformance": ntpEntConformance,
       "ntpEntCompliances": ntpEntCompliances,
       "ntpEntNTPCompliance": ntpEntNTPCompliance,
       "ntpEntSNTPCompliance": ntpEntSNTPCompliance,
       "ntpEntGroups": ntpEntGroups,
       "ntpEntObjectsGroup1": ntpEntObjectsGroup1,
       "ntpEntObjectsGroup2": ntpEntObjectsGroup2,
       "ntpEntNotifGroup": ntpEntNotifGroup}
)
