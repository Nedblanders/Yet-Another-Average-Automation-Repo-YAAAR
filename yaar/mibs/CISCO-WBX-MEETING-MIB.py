# SNMP MIB module (CISCO-WBX-MEETING-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WBX-MEETING-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:21:19 2026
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

(AutonomousType,
 DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "AutonomousType",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoWebExMeetingMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 809)
)
if mibBuilder.loadTexts:
    ciscoWebExMeetingMIB.setRevisions(
        ("2013-05-29 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoWebExMeetingMIB.setLastUpdated("201305290000Z")
if mibBuilder.loadTexts:
    ciscoWebExMeetingMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoWebExMeetingMIB.setContactInfo("Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS Email: cisco-webex-support@cisco.com")
if mibBuilder.loadTexts:
    ciscoWebExMeetingMIB.setDescription("Cisco WebEx Collaboration Host is a software-only system, with hardware independence a key goal. To that end, it will be designed to work only on a VMware virtual platform. Cisco WebEx Collaboration Host consists of various components that allow user to collaborate using web, video, and audio in a meeting. These host components are as follows: i) Web service component - serves the web application to allow user to schedule and start the meeting ii) Web admin service component - serves the web application to allow user to configure, manage, and monitor the whole collaboration platform. iii) meeting service component - serves the WebEx meetingroom application to allow user to share or view, and perform in-session control for the meeting and participants. iv) multi-media service component - serves the VOIP conference application for video and audio. v) telephony service component - serves the in-session control for the audio participants. vi) network-based recording service component - serves to record meeting. Each service component except i and ii as described above could be clustered to run on multiple systems. Each cluster is related to a zone in WebEx terminology. A group of service components that are deployed to make up various zone with failover capability is known as a meeting domain. This MIB provides the common objects that will be monitored by WebEx web monitoring system to indicate performance and capacity issues. This MIB covers following 1. System Resource Utilization 2. Notification resources usage changes")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoWebExCommSysResource(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("cpu", 0),
          ("memory", 1),
          ("swap", 2),
          ("fileDescriptor", 3),
          ("disk", 4))
    )

    if mibBuilder.loadTexts:
        description = "This object is the enumerations for system resources monitored by WebEx system manager. cpu(0) : CPU usage. memory(1) : memory usage. swap(2) : memory swap usage. fileDesciptor(3) : file usage. disk(4) : disk usage."


class CiscoWebExCommSysResMonitoringStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("closed", 0),
          ("open", 1))
    )

    if mibBuilder.loadTexts:
        description = "This object defines the enumerations of resource status. The object is used to monitoring system resources. closed(0) : Resource not available open(1) : Resource available"


# MIB Managed Objects in the order of their OIDs

_CiscoWebExMeetingMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoWebExMeetingMIBNotifs = _CiscoWebExMeetingMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 0)
)
_CiscoWebExMeetingMIBObjects_ObjectIdentity = ObjectIdentity
ciscoWebExMeetingMIBObjects = _CiscoWebExMeetingMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1)
)
_CiscoWebExCommInfo_ObjectIdentity = ObjectIdentity
ciscoWebExCommInfo = _CiscoWebExCommInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 1)
)


class _CwCommSystemVersion_Type(SnmpAdminString):
    """Custom type cwCommSystemVersion based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CwCommSystemVersion_Type.__name__ = "SnmpAdminString"
_CwCommSystemVersion_Object = MibScalar
cwCommSystemVersion = _CwCommSystemVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 1, 1),
    _CwCommSystemVersion_Type()
)
cwCommSystemVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommSystemVersion.setStatus("current")
if mibBuilder.loadTexts:
    cwCommSystemVersion.setDescription("This object provides the version of webEx system.")
_CwCommSystemObjectID_Type = AutonomousType
_CwCommSystemObjectID_Object = MibScalar
cwCommSystemObjectID = _CwCommSystemObjectID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 1, 2),
    _CwCommSystemObjectID_Type()
)
cwCommSystemObjectID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommSystemObjectID.setStatus("current")
if mibBuilder.loadTexts:
    cwCommSystemObjectID.setDescription("This object provides the sysObjectID defined in SNMPv2-MIB")
_CiscoWebExCommSystemResource_ObjectIdentity = ObjectIdentity
ciscoWebExCommSystemResource = _CiscoWebExCommSystemResource_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2)
)
_CwCommCPUUsageObject_ObjectIdentity = ObjectIdentity
cwCommCPUUsageObject = _CwCommCPUUsageObject_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cwCommCPUUsageObject.setStatus("current")
if mibBuilder.loadTexts:
    cwCommCPUUsageObject.setDescription("This object provides the system CPU usage.")


class _CwCommCPUTotalUsage_Type(Gauge32):
    """Custom type cwCommCPUTotalUsage based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CwCommCPUTotalUsage_Type.__name__ = "Gauge32"
_CwCommCPUTotalUsage_Object = MibScalar
cwCommCPUTotalUsage = _CwCommCPUTotalUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 1, 1),
    _CwCommCPUTotalUsage_Type()
)
cwCommCPUTotalUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommCPUTotalUsage.setStatus("current")
if mibBuilder.loadTexts:
    cwCommCPUTotalUsage.setUnits("percent")
if mibBuilder.loadTexts:
    cwCommCPUTotalUsage.setDescription("This object provides the total percentage of CPU usage of a host component. The total CPU usage contains CPU user usage, CPU system usage and CPU nice usage. The CPU user time: CPU time spent in user space. The CPU system time: CPU time spent in kernel space. The CPU nice time: CPU time spent on low priority processes.")


class _CwCommCPUUsageWindow_Type(Gauge32):
    """Custom type cwCommCPUUsageWindow based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60),
    )


_CwCommCPUUsageWindow_Type.__name__ = "Gauge32"
_CwCommCPUUsageWindow_Object = MibScalar
cwCommCPUUsageWindow = _CwCommCPUUsageWindow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 1, 2),
    _CwCommCPUUsageWindow_Type()
)
cwCommCPUUsageWindow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwCommCPUUsageWindow.setStatus("current")
if mibBuilder.loadTexts:
    cwCommCPUUsageWindow.setUnits("Minute")
if mibBuilder.loadTexts:
    cwCommCPUUsageWindow.setDescription("This object controls the duration to wait before sending notification (trap) after a CPU usage threshold is crossed. The notification is sent only if CPU usage crossed a threshold level (normal/minor/major) and remains in the new threshold level over the duration defined in this window.")


class _CwCommCPUTotalNumber_Type(Gauge32):
    """Custom type cwCommCPUTotalNumber based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 64),
    )


_CwCommCPUTotalNumber_Type.__name__ = "Gauge32"
_CwCommCPUTotalNumber_Object = MibScalar
cwCommCPUTotalNumber = _CwCommCPUTotalNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 1, 3),
    _CwCommCPUTotalNumber_Type()
)
cwCommCPUTotalNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommCPUTotalNumber.setStatus("current")
if mibBuilder.loadTexts:
    cwCommCPUTotalNumber.setDescription("This object provides the total number of CPUs on the system.")
_CwCommCPUUsageTable_Object = MibTable
cwCommCPUUsageTable = _CwCommCPUUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 1, 4)
)
if mibBuilder.loadTexts:
    cwCommCPUUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    cwCommCPUUsageTable.setDescription("A list of CPU usage registering on the device.")
_CwCommCPUUsageEntry_Object = MibTableRow
cwCommCPUUsageEntry = _CwCommCPUUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 1, 4, 1)
)
cwCommCPUUsageEntry.setIndexNames(
    (0, "CISCO-WBX-MEETING-MIB", "cwCommCPUIndex"),
)
if mibBuilder.loadTexts:
    cwCommCPUUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwCommCPUUsageEntry.setDescription("An entry containing management information generic to the CPU usage.")


class _CwCommCPUIndex_Type(Unsigned32):
    """Custom type cwCommCPUIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 128),
    )


_CwCommCPUIndex_Type.__name__ = "Unsigned32"
_CwCommCPUIndex_Object = MibTableColumn
cwCommCPUIndex = _CwCommCPUIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 1, 4, 1, 1),
    _CwCommCPUIndex_Type()
)
cwCommCPUIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwCommCPUIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwCommCPUIndex.setDescription("This object uniquely identifies a CPU in the table. Each CPU has its own usage and breakdown values.")


class _CwCommCPUName_Type(SnmpAdminString):
    """Custom type cwCommCPUName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CwCommCPUName_Type.__name__ = "SnmpAdminString"
_CwCommCPUName_Object = MibTableColumn
cwCommCPUName = _CwCommCPUName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 1, 4, 1, 2),
    _CwCommCPUName_Type()
)
cwCommCPUName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommCPUName.setStatus("current")
if mibBuilder.loadTexts:
    cwCommCPUName.setDescription("This object provides the CPU name. For example, 'Intel(R) Xeon(TM) CPU 3.00GHz'.")


class _CwCommCPUUsage_Type(Gauge32):
    """Custom type cwCommCPUUsage based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CwCommCPUUsage_Type.__name__ = "Gauge32"
_CwCommCPUUsage_Object = MibTableColumn
cwCommCPUUsage = _CwCommCPUUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 1, 4, 1, 3),
    _CwCommCPUUsage_Type()
)
cwCommCPUUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommCPUUsage.setStatus("current")
if mibBuilder.loadTexts:
    cwCommCPUUsage.setUnits("percent")
if mibBuilder.loadTexts:
    cwCommCPUUsage.setDescription("This object provides how many percentage of total CPU resource is used. Usually GHz is used for measuring CPU power. Since GHz is too large for measuring some CPU usage categories, KHz is used as the measuring unit. The system speed (in KHz) multiply by the fraction of each CPU sections (e.g. idle, nice, user, etc.) to get the CPU KHz of each category; Khz is used as the unit for all the CPU categories below.")


class _CwCommCPUUsageUser_Type(Gauge32):
    """Custom type cwCommCPUUsageUser based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwCommCPUUsageUser_Type.__name__ = "Gauge32"
_CwCommCPUUsageUser_Object = MibTableColumn
cwCommCPUUsageUser = _CwCommCPUUsageUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 1, 4, 1, 4),
    _CwCommCPUUsageUser_Type()
)
cwCommCPUUsageUser.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommCPUUsageUser.setStatus("current")
if mibBuilder.loadTexts:
    cwCommCPUUsageUser.setUnits("KHz")
if mibBuilder.loadTexts:
    cwCommCPUUsageUser.setDescription("This object provides the CPU power executed in user mode.")


class _CwCommCPUUsageNice_Type(Gauge32):
    """Custom type cwCommCPUUsageNice based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwCommCPUUsageNice_Type.__name__ = "Gauge32"
_CwCommCPUUsageNice_Object = MibTableColumn
cwCommCPUUsageNice = _CwCommCPUUsageNice_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 1, 4, 1, 5),
    _CwCommCPUUsageNice_Type()
)
cwCommCPUUsageNice.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommCPUUsageNice.setStatus("current")
if mibBuilder.loadTexts:
    cwCommCPUUsageNice.setUnits("KHz")
if mibBuilder.loadTexts:
    cwCommCPUUsageNice.setDescription("This object provides the CPU power executed on low priority processes. Nice is a program found on Unix and Linux. It directly maps to a kernel call of the same name. nice is used to invoke a utility or shell script with a particular priority, thus giving the process more or less CPU time than other processes.")


class _CwCommCPUUsageSystem_Type(Gauge32):
    """Custom type cwCommCPUUsageSystem based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwCommCPUUsageSystem_Type.__name__ = "Gauge32"
_CwCommCPUUsageSystem_Object = MibTableColumn
cwCommCPUUsageSystem = _CwCommCPUUsageSystem_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 1, 4, 1, 6),
    _CwCommCPUUsageSystem_Type()
)
cwCommCPUUsageSystem.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommCPUUsageSystem.setStatus("current")
if mibBuilder.loadTexts:
    cwCommCPUUsageSystem.setUnits("KHz")
if mibBuilder.loadTexts:
    cwCommCPUUsageSystem.setDescription("This object provides the CPU power now is executed in kernel mode.")


class _CwCommCPUUsageIdle_Type(Gauge32):
    """Custom type cwCommCPUUsageIdle based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwCommCPUUsageIdle_Type.__name__ = "Gauge32"
_CwCommCPUUsageIdle_Object = MibTableColumn
cwCommCPUUsageIdle = _CwCommCPUUsageIdle_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 1, 4, 1, 7),
    _CwCommCPUUsageIdle_Type()
)
cwCommCPUUsageIdle.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommCPUUsageIdle.setStatus("current")
if mibBuilder.loadTexts:
    cwCommCPUUsageIdle.setUnits("KHz")
if mibBuilder.loadTexts:
    cwCommCPUUsageIdle.setDescription("This object provides the CPU power now is in idle status.")


class _CwCommCPUUsageIOWait_Type(Gauge32):
    """Custom type cwCommCPUUsageIOWait based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwCommCPUUsageIOWait_Type.__name__ = "Gauge32"
_CwCommCPUUsageIOWait_Object = MibTableColumn
cwCommCPUUsageIOWait = _CwCommCPUUsageIOWait_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 1, 4, 1, 8),
    _CwCommCPUUsageIOWait_Type()
)
cwCommCPUUsageIOWait.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommCPUUsageIOWait.setStatus("current")
if mibBuilder.loadTexts:
    cwCommCPUUsageIOWait.setUnits("KHz")
if mibBuilder.loadTexts:
    cwCommCPUUsageIOWait.setDescription("This object provides the CPU power that is spending in wait disk I/O to complete.")


class _CwCommCPUUsageIRQ_Type(Gauge32):
    """Custom type cwCommCPUUsageIRQ based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwCommCPUUsageIRQ_Type.__name__ = "Gauge32"
_CwCommCPUUsageIRQ_Object = MibTableColumn
cwCommCPUUsageIRQ = _CwCommCPUUsageIRQ_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 1, 4, 1, 9),
    _CwCommCPUUsageIRQ_Type()
)
cwCommCPUUsageIRQ.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommCPUUsageIRQ.setStatus("current")
if mibBuilder.loadTexts:
    cwCommCPUUsageIRQ.setUnits("KHz")
if mibBuilder.loadTexts:
    cwCommCPUUsageIRQ.setDescription("This object provides the CPU usage that is spending on handling interrupt request.")


class _CwCommCPUUsageSoftIRQ_Type(Gauge32):
    """Custom type cwCommCPUUsageSoftIRQ based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwCommCPUUsageSoftIRQ_Type.__name__ = "Gauge32"
_CwCommCPUUsageSoftIRQ_Object = MibTableColumn
cwCommCPUUsageSoftIRQ = _CwCommCPUUsageSoftIRQ_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 1, 4, 1, 10),
    _CwCommCPUUsageSoftIRQ_Type()
)
cwCommCPUUsageSoftIRQ.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommCPUUsageSoftIRQ.setStatus("current")
if mibBuilder.loadTexts:
    cwCommCPUUsageSoftIRQ.setUnits("KHz")
if mibBuilder.loadTexts:
    cwCommCPUUsageSoftIRQ.setDescription("This object provides the CPU usage that is spending on handling software interrupt request.")


class _CwCommCPUUsageSteal_Type(Gauge32):
    """Custom type cwCommCPUUsageSteal based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwCommCPUUsageSteal_Type.__name__ = "Gauge32"
_CwCommCPUUsageSteal_Object = MibTableColumn
cwCommCPUUsageSteal = _CwCommCPUUsageSteal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 1, 4, 1, 11),
    _CwCommCPUUsageSteal_Type()
)
cwCommCPUUsageSteal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommCPUUsageSteal.setStatus("current")
if mibBuilder.loadTexts:
    cwCommCPUUsageSteal.setUnits("KHz")
if mibBuilder.loadTexts:
    cwCommCPUUsageSteal.setDescription("This object provides the CPU usage spent on other tasks when running in a virtualized environment.")


class _CwCommCPUUsageCapacitySubTotal_Type(Gauge32):
    """Custom type cwCommCPUUsageCapacitySubTotal based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwCommCPUUsageCapacitySubTotal_Type.__name__ = "Gauge32"
_CwCommCPUUsageCapacitySubTotal_Object = MibTableColumn
cwCommCPUUsageCapacitySubTotal = _CwCommCPUUsageCapacitySubTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 1, 4, 1, 12),
    _CwCommCPUUsageCapacitySubTotal_Type()
)
cwCommCPUUsageCapacitySubTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommCPUUsageCapacitySubTotal.setStatus("current")
if mibBuilder.loadTexts:
    cwCommCPUUsageCapacitySubTotal.setUnits("KHz")
if mibBuilder.loadTexts:
    cwCommCPUUsageCapacitySubTotal.setDescription("This object provides the current total CPU capacity.")
_CwCommCPUMonitoringStatus_Type = CiscoWebExCommSysResMonitoringStatus
_CwCommCPUMonitoringStatus_Object = MibScalar
cwCommCPUMonitoringStatus = _CwCommCPUMonitoringStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 1, 5),
    _CwCommCPUMonitoringStatus_Type()
)
cwCommCPUMonitoringStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommCPUMonitoringStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwCommCPUMonitoringStatus.setDescription("This object provides the monitoring status of CPU resource. closed (0) - Resource not available open (1) - Resource available")


class _CwCommCPUCapacityTotal_Type(Gauge32):
    """Custom type cwCommCPUCapacityTotal based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwCommCPUCapacityTotal_Type.__name__ = "Gauge32"
_CwCommCPUCapacityTotal_Object = MibScalar
cwCommCPUCapacityTotal = _CwCommCPUCapacityTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 1, 6),
    _CwCommCPUCapacityTotal_Type()
)
cwCommCPUCapacityTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommCPUCapacityTotal.setStatus("current")
if mibBuilder.loadTexts:
    cwCommCPUCapacityTotal.setUnits("KHz")
if mibBuilder.loadTexts:
    cwCommCPUCapacityTotal.setDescription("This object provides the overall CPU capacity.")
_CwCommMEMUsageObject_ObjectIdentity = ObjectIdentity
cwCommMEMUsageObject = _CwCommMEMUsageObject_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cwCommMEMUsageObject.setStatus("current")
if mibBuilder.loadTexts:
    cwCommMEMUsageObject.setDescription("This object provides the system memory usage status.")


class _CwCommMEMUsage_Type(Gauge32):
    """Custom type cwCommMEMUsage based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CwCommMEMUsage_Type.__name__ = "Gauge32"
_CwCommMEMUsage_Object = MibScalar
cwCommMEMUsage = _CwCommMEMUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 2, 1),
    _CwCommMEMUsage_Type()
)
cwCommMEMUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommMEMUsage.setStatus("current")
if mibBuilder.loadTexts:
    cwCommMEMUsage.setUnits("percent")
if mibBuilder.loadTexts:
    cwCommMEMUsage.setDescription("This object indicates the physical memory usage of the virtual machine.")
_CwCommMEMMonitoringStatus_Type = CiscoWebExCommSysResMonitoringStatus
_CwCommMEMMonitoringStatus_Object = MibScalar
cwCommMEMMonitoringStatus = _CwCommMEMMonitoringStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 2, 2),
    _CwCommMEMMonitoringStatus_Type()
)
cwCommMEMMonitoringStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommMEMMonitoringStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwCommMEMMonitoringStatus.setDescription("This object provides the monitoring status of memory resource. closed (0) - Resource not available open(1) - Resource available")
_CwCommMEMTotal_Type = Gauge32
_CwCommMEMTotal_Object = MibScalar
cwCommMEMTotal = _CwCommMEMTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 2, 3),
    _CwCommMEMTotal_Type()
)
cwCommMEMTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommMEMTotal.setStatus("current")
if mibBuilder.loadTexts:
    cwCommMEMTotal.setUnits("MBytes")
if mibBuilder.loadTexts:
    cwCommMEMTotal.setDescription("This object provides the total physical memory size of the host")
_CwCommMEMSwapUsageObject_ObjectIdentity = ObjectIdentity
cwCommMEMSwapUsageObject = _CwCommMEMSwapUsageObject_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cwCommMEMSwapUsageObject.setStatus("current")
if mibBuilder.loadTexts:
    cwCommMEMSwapUsageObject.setDescription("This object provides the system memory and swap memory usage.")


class _CwCommMEMSwapUsage_Type(Gauge32):
    """Custom type cwCommMEMSwapUsage based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CwCommMEMSwapUsage_Type.__name__ = "Gauge32"
_CwCommMEMSwapUsage_Object = MibScalar
cwCommMEMSwapUsage = _CwCommMEMSwapUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 3, 1),
    _CwCommMEMSwapUsage_Type()
)
cwCommMEMSwapUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommMEMSwapUsage.setStatus("current")
if mibBuilder.loadTexts:
    cwCommMEMSwapUsage.setUnits("percent")
if mibBuilder.loadTexts:
    cwCommMEMSwapUsage.setDescription("This object provides the host's physical memory usage and swap memory usage.")
_CwCommMEMSwapMonitoringStatus_Type = CiscoWebExCommSysResMonitoringStatus
_CwCommMEMSwapMonitoringStatus_Object = MibScalar
cwCommMEMSwapMonitoringStatus = _CwCommMEMSwapMonitoringStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 3, 2),
    _CwCommMEMSwapMonitoringStatus_Type()
)
cwCommMEMSwapMonitoringStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommMEMSwapMonitoringStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwCommMEMSwapMonitoringStatus.setDescription("This object provides the monitoring status of memory and swap memory. closed (0) - The memory and swap memory status is available open (1) - The memory and swap memory status is not available")
_CwCommSysResourceNotificationObject_ObjectIdentity = ObjectIdentity
cwCommSysResourceNotificationObject = _CwCommSysResourceNotificationObject_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 4)
)
if mibBuilder.loadTexts:
    cwCommSysResourceNotificationObject.setStatus("current")
if mibBuilder.loadTexts:
    cwCommSysResourceNotificationObject.setDescription("This object provides all the notification information.")
_CwCommNotificationHostAddressType_Type = InetAddressType
_CwCommNotificationHostAddressType_Object = MibScalar
cwCommNotificationHostAddressType = _CwCommNotificationHostAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 4, 1),
    _CwCommNotificationHostAddressType_Type()
)
cwCommNotificationHostAddressType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cwCommNotificationHostAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cwCommNotificationHostAddressType.setDescription("This object represents the type of the network address made available through cwCommNotificationHostAddress.")
_CwCommNotificationHostAddress_Type = InetAddress
_CwCommNotificationHostAddress_Object = MibScalar
cwCommNotificationHostAddress = _CwCommNotificationHostAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 4, 2),
    _CwCommNotificationHostAddress_Type()
)
cwCommNotificationHostAddress.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cwCommNotificationHostAddress.setStatus("current")
if mibBuilder.loadTexts:
    cwCommNotificationHostAddress.setDescription("This object provides the host IP address sent with the notification. For example, '10.224.3.49'.")
_CwCommNotificationResName_Type = CiscoWebExCommSysResource
_CwCommNotificationResName_Object = MibScalar
cwCommNotificationResName = _CwCommNotificationResName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 4, 3),
    _CwCommNotificationResName_Type()
)
cwCommNotificationResName.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cwCommNotificationResName.setStatus("current")
if mibBuilder.loadTexts:
    cwCommNotificationResName.setDescription("This object provides the system resource name which is sent with notification. It indicates the named system resource has over pre-defined warning levels. 0. cwCommTtoalCPUUsage, 1. cwCommMemUsage, 2. cwCommMemSwapUsage, 3. open file descriptor (no MIB data) 4. one of the cwCommDiskTotal")
_CwCommNotificationResValue_Type = Unsigned32
_CwCommNotificationResValue_Object = MibScalar
cwCommNotificationResValue = _CwCommNotificationResValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 4, 4),
    _CwCommNotificationResValue_Type()
)
cwCommNotificationResValue.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cwCommNotificationResValue.setStatus("current")
if mibBuilder.loadTexts:
    cwCommNotificationResValue.setDescription("This object provides the system resource usage value with notification.")
_CwCommNotificationSeqNum_Type = Counter32
_CwCommNotificationSeqNum_Object = MibScalar
cwCommNotificationSeqNum = _CwCommNotificationSeqNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 4, 5),
    _CwCommNotificationSeqNum_Type()
)
cwCommNotificationSeqNum.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cwCommNotificationSeqNum.setStatus("current")
if mibBuilder.loadTexts:
    cwCommNotificationSeqNum.setDescription("This object provides sequence number. It's for tracking the order of the Notifications.")
_CwCommDiskUsageObject_ObjectIdentity = ObjectIdentity
cwCommDiskUsageObject = _CwCommDiskUsageObject_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 5)
)
if mibBuilder.loadTexts:
    cwCommDiskUsageObject.setStatus("current")
if mibBuilder.loadTexts:
    cwCommDiskUsageObject.setDescription("This object provides the system's disk usage status.")


class _CwCommDiskUsageCount_Type(Gauge32):
    """Custom type cwCommDiskUsageCount based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CwCommDiskUsageCount_Type.__name__ = "Gauge32"
_CwCommDiskUsageCount_Object = MibScalar
cwCommDiskUsageCount = _CwCommDiskUsageCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 5, 1),
    _CwCommDiskUsageCount_Type()
)
cwCommDiskUsageCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommDiskUsageCount.setStatus("current")
if mibBuilder.loadTexts:
    cwCommDiskUsageCount.setDescription("This object provides the count of how many disks (e.g. local disk, remote disk, meeting recording disk) available in the system.")
_CwCommDiskUsageTable_Object = MibTable
cwCommDiskUsageTable = _CwCommDiskUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 5, 2)
)
if mibBuilder.loadTexts:
    cwCommDiskUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    cwCommDiskUsageTable.setDescription("A list of the detailed disk usage status at the partition level for the host, registering on the device.")
_CwCommDiskUsageEntry_Object = MibTableRow
cwCommDiskUsageEntry = _CwCommDiskUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 5, 2, 1)
)
cwCommDiskUsageEntry.setIndexNames(
    (0, "CISCO-WBX-MEETING-MIB", "cwCommDiskUsageIndex"),
)
if mibBuilder.loadTexts:
    cwCommDiskUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwCommDiskUsageEntry.setDescription("An entry containing management information generic to the disk usage.")


class _CwCommDiskUsageIndex_Type(Unsigned32):
    """Custom type cwCommDiskUsageIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 128),
    )


_CwCommDiskUsageIndex_Type.__name__ = "Unsigned32"
_CwCommDiskUsageIndex_Object = MibTableColumn
cwCommDiskUsageIndex = _CwCommDiskUsageIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 5, 2, 1, 1),
    _CwCommDiskUsageIndex_Type()
)
cwCommDiskUsageIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwCommDiskUsageIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwCommDiskUsageIndex.setDescription("This object is an index of entries in the table that contain management information generic to the disk usage.")


class _CwCommDiskPartitionName_Type(SnmpAdminString):
    """Custom type cwCommDiskPartitionName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CwCommDiskPartitionName_Type.__name__ = "SnmpAdminString"
_CwCommDiskPartitionName_Object = MibTableColumn
cwCommDiskPartitionName = _CwCommDiskPartitionName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 5, 2, 1, 2),
    _CwCommDiskPartitionName_Type()
)
cwCommDiskPartitionName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommDiskPartitionName.setStatus("current")
if mibBuilder.loadTexts:
    cwCommDiskPartitionName.setDescription("this object provides the disk partition name. For example, the partition '/opt', or '/dev' etc.")


class _CwCommDiskUsage_Type(Gauge32):
    """Custom type cwCommDiskUsage based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CwCommDiskUsage_Type.__name__ = "Gauge32"
_CwCommDiskUsage_Object = MibTableColumn
cwCommDiskUsage = _CwCommDiskUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 5, 2, 1, 3),
    _CwCommDiskUsage_Type()
)
cwCommDiskUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommDiskUsage.setStatus("current")
if mibBuilder.loadTexts:
    cwCommDiskUsage.setUnits("percent")
if mibBuilder.loadTexts:
    cwCommDiskUsage.setDescription("This object provides the current disk usage on the host.")


class _CwCommDiskTotal_Type(Gauge32):
    """Custom type cwCommDiskTotal based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CwCommDiskTotal_Type.__name__ = "Gauge32"
_CwCommDiskTotal_Object = MibTableColumn
cwCommDiskTotal = _CwCommDiskTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 5, 2, 1, 4),
    _CwCommDiskTotal_Type()
)
cwCommDiskTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommDiskTotal.setStatus("current")
if mibBuilder.loadTexts:
    cwCommDiskTotal.setUnits("KB")
if mibBuilder.loadTexts:
    cwCommDiskTotal.setDescription("This object provides the total disk space size of this host.")
_CwCommDiskMonitoringStatus_Type = CiscoWebExCommSysResMonitoringStatus
_CwCommDiskMonitoringStatus_Object = MibScalar
cwCommDiskMonitoringStatus = _CwCommDiskMonitoringStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 1, 2, 5, 3),
    _CwCommDiskMonitoringStatus_Type()
)
cwCommDiskMonitoringStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwCommDiskMonitoringStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwCommDiskMonitoringStatus.setDescription("This object provides the monitoring status of disk resource. close (0) - the disk usage status is not available open (1) - the disk usage status is available")
_CiscoWebExMeetingMIBConform_ObjectIdentity = ObjectIdentity
ciscoWebExMeetingMIBConform = _CiscoWebExMeetingMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 2)
)
_CwCommMIBCompliances_ObjectIdentity = ObjectIdentity
cwCommMIBCompliances = _CwCommMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 2, 1)
)
_CwCommMIBGroups_ObjectIdentity = ObjectIdentity
cwCommMIBGroups = _CwCommMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 2, 2)
)

# Managed Objects groups

ciscoWebExCommInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 2, 2, 1)
)
ciscoWebExCommInfoGroup.setObjects(
      *(("CISCO-WBX-MEETING-MIB", "cwCommSystemVersion"),
        ("CISCO-WBX-MEETING-MIB", "cwCommSystemObjectID"))
)
if mibBuilder.loadTexts:
    ciscoWebExCommInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWebExCommInfoGroup.setDescription("This group is a collection of objects representing common host information within Cisco WebEx.")

ciscoWebExCommSystemResourceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 2, 2, 2)
)
ciscoWebExCommSystemResourceGroup.setObjects(
      *(("CISCO-WBX-MEETING-MIB", "cwCommCPUTotalUsage"),
        ("CISCO-WBX-MEETING-MIB", "cwCommCPUUsageWindow"),
        ("CISCO-WBX-MEETING-MIB", "cwCommCPUTotalNumber"),
        ("CISCO-WBX-MEETING-MIB", "cwCommCPUName"),
        ("CISCO-WBX-MEETING-MIB", "cwCommCPUUsage"),
        ("CISCO-WBX-MEETING-MIB", "cwCommCPUMonitoringStatus"),
        ("CISCO-WBX-MEETING-MIB", "cwCommCPUUsageUser"),
        ("CISCO-WBX-MEETING-MIB", "cwCommCPUUsageNice"),
        ("CISCO-WBX-MEETING-MIB", "cwCommCPUUsageSystem"),
        ("CISCO-WBX-MEETING-MIB", "cwCommCPUUsageIdle"),
        ("CISCO-WBX-MEETING-MIB", "cwCommCPUUsageIOWait"),
        ("CISCO-WBX-MEETING-MIB", "cwCommCPUUsageIRQ"),
        ("CISCO-WBX-MEETING-MIB", "cwCommCPUUsageSoftIRQ"),
        ("CISCO-WBX-MEETING-MIB", "cwCommCPUUsageSteal"),
        ("CISCO-WBX-MEETING-MIB", "cwCommCPUUsageCapacitySubTotal"),
        ("CISCO-WBX-MEETING-MIB", "cwCommCPUCapacityTotal"),
        ("CISCO-WBX-MEETING-MIB", "cwCommMEMUsage"),
        ("CISCO-WBX-MEETING-MIB", "cwCommMEMMonitoringStatus"),
        ("CISCO-WBX-MEETING-MIB", "cwCommMEMSwapUsage"),
        ("CISCO-WBX-MEETING-MIB", "cwCommMEMSwapMonitoringStatus"),
        ("CISCO-WBX-MEETING-MIB", "cwCommMEMTotal"),
        ("CISCO-WBX-MEETING-MIB", "cwCommNotificationHostAddressType"),
        ("CISCO-WBX-MEETING-MIB", "cwCommNotificationHostAddress"),
        ("CISCO-WBX-MEETING-MIB", "cwCommNotificationResName"),
        ("CISCO-WBX-MEETING-MIB", "cwCommNotificationResValue"),
        ("CISCO-WBX-MEETING-MIB", "cwCommNotificationSeqNum"),
        ("CISCO-WBX-MEETING-MIB", "cwCommDiskUsageCount"),
        ("CISCO-WBX-MEETING-MIB", "cwCommDiskPartitionName"),
        ("CISCO-WBX-MEETING-MIB", "cwCommDiskUsage"),
        ("CISCO-WBX-MEETING-MIB", "cwCommDiskTotal"),
        ("CISCO-WBX-MEETING-MIB", "cwCommDiskMonitoringStatus"))
)
if mibBuilder.loadTexts:
    ciscoWebExCommSystemResourceGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWebExCommSystemResourceGroup.setDescription("this group is a collection of objects representing system resource information of the host.")


# Notification objects

cwCommSystemResourceUsageNormalEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 0, 1)
)
cwCommSystemResourceUsageNormalEvent.setObjects(
      *(("CISCO-WBX-MEETING-MIB", "cwCommNotificationHostAddressType"),
        ("CISCO-WBX-MEETING-MIB", "cwCommNotificationHostAddress"),
        ("CISCO-WBX-MEETING-MIB", "cwCommNotificationResName"),
        ("CISCO-WBX-MEETING-MIB", "cwCommNotificationResValue"),
        ("CISCO-WBX-MEETING-MIB", "cwCommNotificationSeqNum"))
)
if mibBuilder.loadTexts:
    cwCommSystemResourceUsageNormalEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwCommSystemResourceUsageNormalEvent.setDescription("This notification indicates that some system resource usage changes to the normal status. System could send out this notification once one of the following cases happens: 1. The cwCommCPUUsage value of one CPU changes to be less than the value of pre-defined CPU Minor Threshold. 2. The value of cwCommMEMUsage changes to be less than the value of pre-defined MEM Minor Threshold. 3. The value of cwCommMEMSwapUsage changes to be less than in the value of pre-defined MEM SwapMinor Threshold. 4. The value of cwCommFileUsage changes to be less than the value of pre-defined File Minor Threshold. 5. The value of cwCommDiskUsage on one disk changes to be less than the value of pre-defined Disk Minor Threshold.")

cwCommSystemResourceUsageMinorEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 0, 2)
)
cwCommSystemResourceUsageMinorEvent.setObjects(
      *(("CISCO-WBX-MEETING-MIB", "cwCommNotificationHostAddressType"),
        ("CISCO-WBX-MEETING-MIB", "cwCommNotificationHostAddress"),
        ("CISCO-WBX-MEETING-MIB", "cwCommNotificationResName"),
        ("CISCO-WBX-MEETING-MIB", "cwCommNotificationResValue"),
        ("CISCO-WBX-MEETING-MIB", "cwCommNotificationSeqNum"))
)
if mibBuilder.loadTexts:
    cwCommSystemResourceUsageMinorEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwCommSystemResourceUsageMinorEvent.setDescription("This notification indicates that some system resource usage changes to the minor status. System could send out this notification once one of the following cases happens: 1. The cwCommCPUUsage value of one CPU changes to be larger than or equal to the value of pre-defined CPU Minor Threshold and be less than the value of cwCommCPUMajorThreshold. 2. The cwCommMEMUsage value changes to be larger than or equal to the value of the pre-defined MEM Minor Threshold and be less than the value of pre-defined MEM Major Threshold. 3. The cwCommMEMSwapUsage value changes to be larger than or equal to the value of pre-defined MEM Swap Minor Threshold and be less than the value of pre-defined MEM Swap Major Threshold. 4. The cwCommFileUsage value changes to be larger than or equal to the value of pre-defined File Minor Threshold and be less than the value of pre-defined File Major Threshold. 5. The cwCommDiskUsage value of one disk changes to be larger than or equal to the value of pre-defined Disk Minor Threshold and be less than the value of pre-defined Disk Major Threshold. The minor notification means the system has some issues, the system administrator needs to pay attention.")

cwCommSystemResourceUsageMajorEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 0, 3)
)
cwCommSystemResourceUsageMajorEvent.setObjects(
      *(("CISCO-WBX-MEETING-MIB", "cwCommNotificationHostAddressType"),
        ("CISCO-WBX-MEETING-MIB", "cwCommNotificationHostAddress"),
        ("CISCO-WBX-MEETING-MIB", "cwCommNotificationResName"),
        ("CISCO-WBX-MEETING-MIB", "cwCommNotificationResValue"),
        ("CISCO-WBX-MEETING-MIB", "cwCommNotificationSeqNum"))
)
if mibBuilder.loadTexts:
    cwCommSystemResourceUsageMajorEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwCommSystemResourceUsageMajorEvent.setDescription("This notification indicates that some system resource usage changes to the major status. System could send out this notification once one of the following cases happens: 1. The cwCommCPUUsage value of one CPU changes to be larger than or equal to the value of pre-defined CPU Major Threshold. 2. The cwCommMEMUsage value changes to be larger than or equal to the value of pre-defined MEM Major Threshold. 3. The cwCommMEMSwapUsage value changes to be larger than or equal to the value of pre-defined MEM Swap Major Threshold. 4. The cwCommFileUsage value changes to be larger than or equal to the value of pre-defined File Major Threshold. 5. The cwCommDiskUsage value of one disk changes to be larger than or equal to the value of pre-defined Disk Major Threshold. The major notification means the system is in critical status, it needs the system administrator to take action immediately.")


# Notifications groups

ciscoWebExMeetingMIBNotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 2, 2, 3)
)
ciscoWebExMeetingMIBNotifsGroup.setObjects(
      *(("CISCO-WBX-MEETING-MIB", "cwCommSystemResourceUsageNormalEvent"),
        ("CISCO-WBX-MEETING-MIB", "cwCommSystemResourceUsageMinorEvent"),
        ("CISCO-WBX-MEETING-MIB", "cwCommSystemResourceUsageMajorEvent"))
)
if mibBuilder.loadTexts:
    ciscoWebExMeetingMIBNotifsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWebExMeetingMIBNotifsGroup.setDescription("This group defines the notifications generated by this MIB module.")


# Agent capabilities


# Module compliance

cwCommMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 809, 2, 1, 1)
)
cwCommMIBCompliance.setObjects(
      *(("CISCO-WBX-MEETING-MIB", "ciscoWebExCommInfoGroup"),
        ("CISCO-WBX-MEETING-MIB", "ciscoWebExCommSystemResourceGroup"),
        ("CISCO-WBX-MEETING-MIB", "ciscoWebExMeetingMIBNotifsGroup"))
)
if mibBuilder.loadTexts:
    cwCommMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwCommMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco WebEx Common MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WBX-MEETING-MIB",
    **{"CiscoWebExCommSysResource": CiscoWebExCommSysResource,
       "CiscoWebExCommSysResMonitoringStatus": CiscoWebExCommSysResMonitoringStatus,
       "ciscoWebExMeetingMIB": ciscoWebExMeetingMIB,
       "ciscoWebExMeetingMIBNotifs": ciscoWebExMeetingMIBNotifs,
       "cwCommSystemResourceUsageNormalEvent": cwCommSystemResourceUsageNormalEvent,
       "cwCommSystemResourceUsageMinorEvent": cwCommSystemResourceUsageMinorEvent,
       "cwCommSystemResourceUsageMajorEvent": cwCommSystemResourceUsageMajorEvent,
       "ciscoWebExMeetingMIBObjects": ciscoWebExMeetingMIBObjects,
       "ciscoWebExCommInfo": ciscoWebExCommInfo,
       "cwCommSystemVersion": cwCommSystemVersion,
       "cwCommSystemObjectID": cwCommSystemObjectID,
       "ciscoWebExCommSystemResource": ciscoWebExCommSystemResource,
       "cwCommCPUUsageObject": cwCommCPUUsageObject,
       "cwCommCPUTotalUsage": cwCommCPUTotalUsage,
       "cwCommCPUUsageWindow": cwCommCPUUsageWindow,
       "cwCommCPUTotalNumber": cwCommCPUTotalNumber,
       "cwCommCPUUsageTable": cwCommCPUUsageTable,
       "cwCommCPUUsageEntry": cwCommCPUUsageEntry,
       "cwCommCPUIndex": cwCommCPUIndex,
       "cwCommCPUName": cwCommCPUName,
       "cwCommCPUUsage": cwCommCPUUsage,
       "cwCommCPUUsageUser": cwCommCPUUsageUser,
       "cwCommCPUUsageNice": cwCommCPUUsageNice,
       "cwCommCPUUsageSystem": cwCommCPUUsageSystem,
       "cwCommCPUUsageIdle": cwCommCPUUsageIdle,
       "cwCommCPUUsageIOWait": cwCommCPUUsageIOWait,
       "cwCommCPUUsageIRQ": cwCommCPUUsageIRQ,
       "cwCommCPUUsageSoftIRQ": cwCommCPUUsageSoftIRQ,
       "cwCommCPUUsageSteal": cwCommCPUUsageSteal,
       "cwCommCPUUsageCapacitySubTotal": cwCommCPUUsageCapacitySubTotal,
       "cwCommCPUMonitoringStatus": cwCommCPUMonitoringStatus,
       "cwCommCPUCapacityTotal": cwCommCPUCapacityTotal,
       "cwCommMEMUsageObject": cwCommMEMUsageObject,
       "cwCommMEMUsage": cwCommMEMUsage,
       "cwCommMEMMonitoringStatus": cwCommMEMMonitoringStatus,
       "cwCommMEMTotal": cwCommMEMTotal,
       "cwCommMEMSwapUsageObject": cwCommMEMSwapUsageObject,
       "cwCommMEMSwapUsage": cwCommMEMSwapUsage,
       "cwCommMEMSwapMonitoringStatus": cwCommMEMSwapMonitoringStatus,
       "cwCommSysResourceNotificationObject": cwCommSysResourceNotificationObject,
       "cwCommNotificationHostAddressType": cwCommNotificationHostAddressType,
       "cwCommNotificationHostAddress": cwCommNotificationHostAddress,
       "cwCommNotificationResName": cwCommNotificationResName,
       "cwCommNotificationResValue": cwCommNotificationResValue,
       "cwCommNotificationSeqNum": cwCommNotificationSeqNum,
       "cwCommDiskUsageObject": cwCommDiskUsageObject,
       "cwCommDiskUsageCount": cwCommDiskUsageCount,
       "cwCommDiskUsageTable": cwCommDiskUsageTable,
       "cwCommDiskUsageEntry": cwCommDiskUsageEntry,
       "cwCommDiskUsageIndex": cwCommDiskUsageIndex,
       "cwCommDiskPartitionName": cwCommDiskPartitionName,
       "cwCommDiskUsage": cwCommDiskUsage,
       "cwCommDiskTotal": cwCommDiskTotal,
       "cwCommDiskMonitoringStatus": cwCommDiskMonitoringStatus,
       "ciscoWebExMeetingMIBConform": ciscoWebExMeetingMIBConform,
       "cwCommMIBCompliances": cwCommMIBCompliances,
       "cwCommMIBCompliance": cwCommMIBCompliance,
       "cwCommMIBGroups": cwCommMIBGroups,
       "ciscoWebExCommInfoGroup": ciscoWebExCommInfoGroup,
       "ciscoWebExCommSystemResourceGroup": ciscoWebExCommSystemResourceGroup,
       "ciscoWebExMeetingMIBNotifsGroup": ciscoWebExMeetingMIBNotifsGroup}
)
