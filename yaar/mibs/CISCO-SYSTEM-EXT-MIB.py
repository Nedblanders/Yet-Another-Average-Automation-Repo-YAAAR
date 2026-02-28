# SNMP MIB module (CISCO-SYSTEM-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SYSTEM-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:08:24 2026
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

(EntPhysicalIndexOrZero,
 TimeIntervalSec) = mibBuilder.importSymbols(
    "CISCO-TC",
    "EntPhysicalIndexOrZero",
    "TimeIntervalSec")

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

(sysName,) = mibBuilder.importSymbols(
    "SNMPv2-MIB",
    "sysName")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoSystemExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 305)
)
if mibBuilder.loadTexts:
    ciscoSystemExtMIB.setRevisions(
        ("2016-07-19 00:00",
         "2016-06-07 00:00",
         "2015-08-19 00:00",
         "2007-08-06 00:00",
         "2006-11-29 00:00",
         "2006-09-25 00:00",
         "2005-11-09 00:00",
         "2005-06-14 00:00",
         "2004-04-19 00:00",
         "2003-05-02 00:00",
         "2003-03-02 00:00",
         "2002-11-19 00:00",
         "2002-10-04 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSystemExtMIB.setLastUpdated("201606140000Z")
if mibBuilder.loadTexts:
    ciscoSystemExtMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoSystemExtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553 -NETS E-mail: cs-san@cisco.com")
if mibBuilder.loadTexts:
    ciscoSystemExtMIB.setDescription("MIB module for monitoring High Availability, SNMP SET errors and bandwidths. This mib module also provides the information on core files that are generated in the system. GLOSSARY FIPS Federal Information Processing Standards Publication.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CseHaRestartReason(TextualConvention, Integer32):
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
              14)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("ungracefulExit", 2),
          ("otherSignal", 3),
          ("sigterm", 4),
          ("softwareUpgrade", 5),
          ("configUpdate", 6),
          ("configRemove", 7),
          ("shutdown", 8),
          ("aborted", 9),
          ("heartbeatFailure", 10),
          ("userTerminate", 11),
          ("gracefulExit", 12),
          ("noCallHomeFailure", 13),
          ("serviceTimeout", 14))
    )

    if mibBuilder.loadTexts:
        description = "Reason codes for the restart of a service. unknown (1) - ungraceful exit ungracefulExit (2) - ungraceful exit otherSignal (3) - service got some other signal sigterm (4) - received SIGTERM softwareUpgrade (5) - software upgrade configUpdate (6) - config update configRemove (7) - config removal shutdown (8) - manually shutdown aborted (9) - aborted heartbeatFailure (10) - heartbeat failure userTerminate (11) - user termination gracefulExit (12) - graceful exit failureNoCallhome (13)- service exited but it does not want a callhome message to be generated serviceTimeout (14) - service timeout"


class CiscoMaintModeState(TextualConvention, Integer32):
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
        *(("normal", 1),
          ("maintenance", 2),
          ("unplannedMaint", 3))
    )

    if mibBuilder.loadTexts:
        description = "Maintenance Mode state for the system. normal (1) - normal operational state maintenance (2) - maintenance mode operational state unplannedMaint (3) - unplanned maintenance state"


# MIB Managed Objects in the order of their OIDs

_CiscoSystemExtMIBNotifsPrefix_ObjectIdentity = ObjectIdentity
ciscoSystemExtMIBNotifsPrefix = _CiscoSystemExtMIBNotifsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 0)
)
_CiscoSystemExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSystemExtMIBObjects = _CiscoSystemExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1)
)
_CiscoSysInfoGroup_ObjectIdentity = ObjectIdentity
ciscoSysInfoGroup = _CiscoSysInfoGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 1)
)


class _CseSysCPUUtilization_Type(Gauge32):
    """Custom type cseSysCPUUtilization based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CseSysCPUUtilization_Type.__name__ = "Gauge32"
_CseSysCPUUtilization_Object = MibScalar
cseSysCPUUtilization = _CseSysCPUUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 1, 1),
    _CseSysCPUUtilization_Type()
)
cseSysCPUUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseSysCPUUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cseSysCPUUtilization.setUnits("%")
if mibBuilder.loadTexts:
    cseSysCPUUtilization.setDescription("The average utilization of CPU on the active supervisor.")


class _CseSysMemoryUtilization_Type(Gauge32):
    """Custom type cseSysMemoryUtilization based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CseSysMemoryUtilization_Type.__name__ = "Gauge32"
_CseSysMemoryUtilization_Object = MibScalar
cseSysMemoryUtilization = _CseSysMemoryUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 1, 2),
    _CseSysMemoryUtilization_Type()
)
cseSysMemoryUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseSysMemoryUtilization.setStatus("current")
if mibBuilder.loadTexts:
    cseSysMemoryUtilization.setUnits("%")
if mibBuilder.loadTexts:
    cseSysMemoryUtilization.setDescription("The average utilization of memory on the active supervisor.")
_CseSysConfLastChange_Type = DateAndTime
_CseSysConfLastChange_Object = MibScalar
cseSysConfLastChange = _CseSysConfLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 1, 3),
    _CseSysConfLastChange_Type()
)
cseSysConfLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseSysConfLastChange.setStatus("current")
if mibBuilder.loadTexts:
    cseSysConfLastChange.setDescription("The local date and time when the configuration was last changed. This object will be set to zero on power cycle or on reboot of the system. Also, if the clock is changed on local system it is set to zero.")


class _CseSysAutoSync_Type(Integer32):
    """Custom type cseSysAutoSync based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("sync", 1),
          ("noSync", 2))
    )


_CseSysAutoSync_Type.__name__ = "Integer32"
_CseSysAutoSync_Object = MibScalar
cseSysAutoSync = _CseSysAutoSync_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 1, 4),
    _CseSysAutoSync_Type()
)
cseSysAutoSync.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseSysAutoSync.setStatus("current")
if mibBuilder.loadTexts:
    cseSysAutoSync.setDescription("The state of the auto synchronization of images between the active and standby supervisor. Setting the value to sync when the existing value is sync, has no effect on the operation.")


class _CseSysAutoSyncState_Type(Integer32):
    """Custom type cseSysAutoSyncState based on Integer32"""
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
        *(("inProgress", 1),
          ("succeeded", 2),
          ("failed", 3),
          ("notStarted", 4))
    )


_CseSysAutoSyncState_Type.__name__ = "Integer32"
_CseSysAutoSyncState_Object = MibScalar
cseSysAutoSyncState = _CseSysAutoSyncState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 1, 5),
    _CseSysAutoSyncState_Type()
)
cseSysAutoSyncState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseSysAutoSyncState.setStatus("current")
if mibBuilder.loadTexts:
    cseSysAutoSyncState.setDescription("The status of the current auto synchronization process, or if no such process is in progress, then the state of the most recent one. The value 'notStarted' indicates no auto synchronization process has occurred recently.")


class _CseWriteErase_Type(Integer32):
    """Custom type cseWriteErase based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("noOp", 1),
          ("eraseAll", 2))
    )


_CseWriteErase_Type.__name__ = "Integer32"
_CseWriteErase_Object = MibScalar
cseWriteErase = _CseWriteErase_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 1, 6),
    _CseWriteErase_Type()
)
cseWriteErase.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseWriteErase.setStatus("current")
if mibBuilder.loadTexts:
    cseWriteErase.setDescription("This object is used to initiate a write erase on the device's saved configuration file(s) from which the device loads its configuration when it restarts. If the value of this object is set to 'eraseAll', then all the saved configurations are removed. No action is taken when the this object is set to 'noOp'. When read, the value of this object is always 'noOp'.")


class _CseSysConsolePortStatus_Type(Integer32):
    """Custom type cseSysConsolePortStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("connected", 1),
          ("notConnected", 2))
    )


_CseSysConsolePortStatus_Type.__name__ = "Integer32"
_CseSysConsolePortStatus_Object = MibScalar
cseSysConsolePortStatus = _CseSysConsolePortStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 1, 7),
    _CseSysConsolePortStatus_Type()
)
cseSysConsolePortStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseSysConsolePortStatus.setStatus("current")
if mibBuilder.loadTexts:
    cseSysConsolePortStatus.setDescription("This object describes the status of the console port on this device. The status 'connected' means that there is a cable attached to the console port. The status 'notConnected' means that there is no connection out of the console port.")


class _CseSysTelnetServiceActivation_Type(TruthValue):
    """Custom type cseSysTelnetServiceActivation based on TruthValue"""
    defaultValue = 1


_CseSysTelnetServiceActivation_Type.__name__ = "TruthValue"
_CseSysTelnetServiceActivation_Object = MibScalar
cseSysTelnetServiceActivation = _CseSysTelnetServiceActivation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 1, 8),
    _CseSysTelnetServiceActivation_Type()
)
cseSysTelnetServiceActivation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseSysTelnetServiceActivation.setStatus("current")
if mibBuilder.loadTexts:
    cseSysTelnetServiceActivation.setDescription("Enables or disables the Telnet service on the device. In other words, it enables or disables the telneting to the device.")


class _CseSysFIPSModeActivation_Type(TruthValue):
    """Custom type cseSysFIPSModeActivation based on TruthValue"""
    defaultValue = 2


_CseSysFIPSModeActivation_Type.__name__ = "TruthValue"
_CseSysFIPSModeActivation_Object = MibScalar
cseSysFIPSModeActivation = _CseSysFIPSModeActivation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 1, 9),
    _CseSysFIPSModeActivation_Type()
)
cseSysFIPSModeActivation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cseSysFIPSModeActivation.setStatus("current")
if mibBuilder.loadTexts:
    cseSysFIPSModeActivation.setReference("FIPS PUB 140-2 Security Requirements for Cryptographic Modules")
if mibBuilder.loadTexts:
    cseSysFIPSModeActivation.setDescription("The object to enable/disable FIPS mode on the device. FIPS 140-2 is a set of security requirements for cryptographic modules and it details the U.S. Government requirements for cryptographic modules. A module will comprise both hardware and software, eg a datacenter switching or routing module. The module is said to be in FIPS enabled mode when a request is recieved to enable the FIPS mode and a set of self-tests are successfully run in response to the request. If the self-tests fail, then an appropriate error is returned.")
_CseSysUpTime_Type = TimeIntervalSec
_CseSysUpTime_Object = MibScalar
cseSysUpTime = _CseSysUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 1, 10),
    _CseSysUpTime_Type()
)
cseSysUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseSysUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cseSysUpTime.setUnits("Seconds")
if mibBuilder.loadTexts:
    cseSysUpTime.setDescription("The time (in seconds) since the entire system was last re-initialized as a result of reload. The initialization being system loaded and running with a system image software on the first active supervisor (SUP). In High Availibility (HA) capable system / System that provides Supervisor module redundancy, this uptime indicates time elapsed since the first active SUP was booted. This will not change even if the active SUP goes down and stand-by takes over as active.")
_CiscoSysErrorGroup_ObjectIdentity = ObjectIdentity
ciscoSysErrorGroup = _CiscoSysErrorGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 2)
)
_CseSnmpErrorTable_Object = MibTable
cseSnmpErrorTable = _CseSnmpErrorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cseSnmpErrorTable.setStatus("current")
if mibBuilder.loadTexts:
    cseSnmpErrorTable.setDescription("A table containing information about the errors which have recently caused the generation of a SNMP Response PDU with a non-zero value in its error-status field for SNMP Set Response PDU. This table serves as an extension to the SNMP's error status when a SNMP Set request fails. SNMP returns only a pre-defined set of standard error codes which does not convey the specific cause for an error. Typically, there is an incumbent and sizable burden on the configuration application to determine if the configuration request failure is the result of a resource issue, a security issue, or an application error (like an object depending on some other objects). So from a user perspective, it is important that a specific error be made known. Ideally, when a 'badValue' error occurs for a given set request, an application can query the command responder for more details on the error. This table provides a framework for the command responders to provide more information on the SET errors. It is up to the implementation to create entries in this table for either only certain SNMP errors or all of the SNMP errors. Note that only most recent incarnation of an entry is kept in this table.")
_CseSnmpErrorEntry_Object = MibTableRow
cseSnmpErrorEntry = _CseSnmpErrorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 2, 1, 1)
)
cseSnmpErrorEntry.setIndexNames(
    (0, "CISCO-SYSTEM-EXT-MIB", "cseSnmpErrorAddressType"),
    (0, "CISCO-SYSTEM-EXT-MIB", "cseSnmpErrorAddress"),
    (0, "CISCO-SYSTEM-EXT-MIB", "cseSnmpErrorRequestId"),
)
if mibBuilder.loadTexts:
    cseSnmpErrorEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseSnmpErrorEntry.setDescription("An entry (conceptual row) in the cseSnmpErrorTable, containing information about an error which has recently caused a SNMP SetRequest to fail. An entry is created by the agent on the occurrence of an error, and is deleted approximately 5 minutes later. The reasons for this are : - to prevent old entries clogging the table. - optimal utilization of the resources like memory.")
_CseSnmpErrorAddressType_Type = InetAddressType
_CseSnmpErrorAddressType_Object = MibTableColumn
cseSnmpErrorAddressType = _CseSnmpErrorAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 2, 1, 1, 1),
    _CseSnmpErrorAddressType_Type()
)
cseSnmpErrorAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseSnmpErrorAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cseSnmpErrorAddressType.setDescription("The type of address from which the error-ed SetRequest originated.")
_CseSnmpErrorAddress_Type = InetAddress
_CseSnmpErrorAddress_Object = MibTableColumn
cseSnmpErrorAddress = _CseSnmpErrorAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 2, 1, 1, 2),
    _CseSnmpErrorAddress_Type()
)
cseSnmpErrorAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseSnmpErrorAddress.setStatus("current")
if mibBuilder.loadTexts:
    cseSnmpErrorAddress.setDescription("The address from which the error-ed SetRequest originated.")
_CseSnmpErrorRequestId_Type = Unsigned32
_CseSnmpErrorRequestId_Object = MibTableColumn
cseSnmpErrorRequestId = _CseSnmpErrorRequestId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 2, 1, 1, 3),
    _CseSnmpErrorRequestId_Type()
)
cseSnmpErrorRequestId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseSnmpErrorRequestId.setStatus("current")
if mibBuilder.loadTexts:
    cseSnmpErrorRequestId.setDescription("The request-id of the error-ed SetRequest.")
_CseSnmpErrorCode_Type = Unsigned32
_CseSnmpErrorCode_Object = MibTableColumn
cseSnmpErrorCode = _CseSnmpErrorCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 2, 1, 1, 4),
    _CseSnmpErrorCode_Type()
)
cseSnmpErrorCode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseSnmpErrorCode.setStatus("current")
if mibBuilder.loadTexts:
    cseSnmpErrorCode.setDescription("The code for the Mib object specific error which caused a SetRequest to fail. This error code is platform-specific and for debugging purposes only. For information on this code, the corresponding instance of cseSnmpErrorDescription must be used. This code is not the same as the value contained in the error-status field of SNMP Response PDU.")
_CseSnmpErrorDescription_Type = SnmpAdminString
_CseSnmpErrorDescription_Object = MibTableColumn
cseSnmpErrorDescription = _CseSnmpErrorDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 2, 1, 1, 5),
    _CseSnmpErrorDescription_Type()
)
cseSnmpErrorDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseSnmpErrorDescription.setStatus("current")
if mibBuilder.loadTexts:
    cseSnmpErrorDescription.setDescription("The error description for the error happened for the SetRequest.")
_CiscoHaGroup_ObjectIdentity = ObjectIdentity
ciscoHaGroup = _CiscoHaGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 3)
)
_CseHaRestartReason_Type = CseHaRestartReason
_CseHaRestartReason_Object = MibScalar
cseHaRestartReason = _CseHaRestartReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 3, 2),
    _CseHaRestartReason_Type()
)
cseHaRestartReason.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cseHaRestartReason.setStatus("current")
if mibBuilder.loadTexts:
    cseHaRestartReason.setDescription("The reason for most recent restart of a service on the 'active' supervisor.")
_CseHaRestartStateless_Type = TruthValue
_CseHaRestartStateless_Object = MibScalar
cseHaRestartStateless = _CseHaRestartStateless_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 3, 3),
    _CseHaRestartStateless_Type()
)
cseHaRestartStateless.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cseHaRestartStateless.setStatus("current")
if mibBuilder.loadTexts:
    cseHaRestartStateless.setDescription("Tells if the most recent restart of a service on the 'active' supervisor was 'stateless' or not. A 'stateless' restart of a service is where no runtime information is preserved while restarting the service.")


class _CseHaRestartService_Type(SnmpAdminString):
    """Custom type cseHaRestartService based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CseHaRestartService_Type.__name__ = "SnmpAdminString"
_CseHaRestartService_Object = MibScalar
cseHaRestartService = _CseHaRestartService_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 3, 4),
    _CseHaRestartService_Type()
)
cseHaRestartService.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cseHaRestartService.setStatus("current")
if mibBuilder.loadTexts:
    cseHaRestartService.setDescription("Name of the service (or process) that was restarted on the 'active' supervisor.")
_CseHaNotification_ObjectIdentity = ObjectIdentity
cseHaNotification = _CseHaNotification_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 3, 5)
)
_CseHaNotificationPrefix_ObjectIdentity = ObjectIdentity
cseHaNotificationPrefix = _CseHaNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 3, 5, 0)
)


class _CseHaShutDownReason_Type(SnmpAdminString):
    """Custom type cseHaShutDownReason based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CseHaShutDownReason_Type.__name__ = "SnmpAdminString"
_CseHaShutDownReason_Object = MibScalar
cseHaShutDownReason = _CseHaShutDownReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 3, 6),
    _CseHaShutDownReason_Type()
)
cseHaShutDownReason.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cseHaShutDownReason.setStatus("current")
if mibBuilder.loadTexts:
    cseHaShutDownReason.setDescription("The description of the reason as to why the system is going to go down.")
_CiscoSwFailureGroup_ObjectIdentity = ObjectIdentity
ciscoSwFailureGroup = _CiscoSwFailureGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 4)
)


class _CseSwCorePath_Type(SnmpAdminString):
    """Custom type cseSwCorePath based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CseSwCorePath_Type.__name__ = "SnmpAdminString"
_CseSwCorePath_Object = MibScalar
cseSwCorePath = _CseSwCorePath_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 4, 1),
    _CseSwCorePath_Type()
)
cseSwCorePath.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseSwCorePath.setStatus("current")
if mibBuilder.loadTexts:
    cseSwCorePath.setDescription("Provides the path where the software cores are stored on the system. The management application can use this path to copy the cores from the system using CISCO-FLASH-MIB.")
_CseSwCoresTable_Object = MibTable
cseSwCoresTable = _CseSwCoresTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cseSwCoresTable.setStatus("current")
if mibBuilder.loadTexts:
    cseSwCoresTable.setDescription("A table containing information about the system cores that have been generated as an effect of some system failures.")
_CseSwCoresEntry_Object = MibTableRow
cseSwCoresEntry = _CseSwCoresEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 4, 2, 1)
)
cseSwCoresEntry.setIndexNames(
    (0, "CISCO-SYSTEM-EXT-MIB", "cseSwCoresModule"),
    (0, "CISCO-SYSTEM-EXT-MIB", "cseSwCoresProcName"),
    (0, "CISCO-SYSTEM-EXT-MIB", "cseSwCoresInstance"),
)
if mibBuilder.loadTexts:
    cseSwCoresEntry.setStatus("current")
if mibBuilder.loadTexts:
    cseSwCoresEntry.setDescription("An entry (conceptual row) in the cseSwCoresTable, containing information about cores that have been generated.")
_CseSwCoresModule_Type = EntPhysicalIndexOrZero
_CseSwCoresModule_Object = MibTableColumn
cseSwCoresModule = _CseSwCoresModule_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 4, 2, 1, 1),
    _CseSwCoresModule_Type()
)
cseSwCoresModule.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseSwCoresModule.setStatus("current")
if mibBuilder.loadTexts:
    cseSwCoresModule.setDescription("The physical module on which the process crashed.")


class _CseSwCoresProcName_Type(SnmpAdminString):
    """Custom type cseSwCoresProcName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CseSwCoresProcName_Type.__name__ = "SnmpAdminString"
_CseSwCoresProcName_Object = MibTableColumn
cseSwCoresProcName = _CseSwCoresProcName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 4, 2, 1, 2),
    _CseSwCoresProcName_Type()
)
cseSwCoresProcName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseSwCoresProcName.setStatus("current")
if mibBuilder.loadTexts:
    cseSwCoresProcName.setDescription("The name of the process that crashed and generated core.")
_CseSwCoresInstance_Type = Unsigned32
_CseSwCoresInstance_Object = MibTableColumn
cseSwCoresInstance = _CseSwCoresInstance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 4, 2, 1, 3),
    _CseSwCoresInstance_Type()
)
cseSwCoresInstance.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cseSwCoresInstance.setStatus("current")
if mibBuilder.loadTexts:
    cseSwCoresInstance.setDescription("The instance of the core for a process identified by cseSwCoresProcName and on the module identified by cseSwCoresModule. To uniquely identify a core, the module number and process name are not sufficient as there could be multiple cores for the same module number and process name.")
_CseSwCoresPID_Type = Unsigned32
_CseSwCoresPID_Object = MibTableColumn
cseSwCoresPID = _CseSwCoresPID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 4, 2, 1, 4),
    _CseSwCoresPID_Type()
)
cseSwCoresPID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseSwCoresPID.setStatus("current")
if mibBuilder.loadTexts:
    cseSwCoresPID.setDescription("The process identifier of the process that dumped the core.")
_CseSwCoresTimeCreated_Type = DateAndTime
_CseSwCoresTimeCreated_Object = MibTableColumn
cseSwCoresTimeCreated = _CseSwCoresTimeCreated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 4, 2, 1, 5),
    _CseSwCoresTimeCreated_Type()
)
cseSwCoresTimeCreated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseSwCoresTimeCreated.setStatus("current")
if mibBuilder.loadTexts:
    cseSwCoresTimeCreated.setDescription("The time at which the core was created.")
_CseSwCoresSlotNum_Type = Unsigned32
_CseSwCoresSlotNum_Object = MibTableColumn
cseSwCoresSlotNum = _CseSwCoresSlotNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 4, 2, 1, 6),
    _CseSwCoresSlotNum_Type()
)
cseSwCoresSlotNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseSwCoresSlotNum.setStatus("current")
if mibBuilder.loadTexts:
    cseSwCoresSlotNum.setDescription("The slot number corresponding to the cseSwCoresModule in this chassis.")
_CseSwCoresFileName_Type = SnmpAdminString
_CseSwCoresFileName_Object = MibTableColumn
cseSwCoresFileName = _CseSwCoresFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 4, 2, 1, 7),
    _CseSwCoresFileName_Type()
)
cseSwCoresFileName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseSwCoresFileName.setStatus("current")
if mibBuilder.loadTexts:
    cseSwCoresFileName.setDescription("This object contains the core file-name(including the path, relative to the value in the cseSwCorePath object). If the cseSwCorePath contains zero length octet string, then this object will contain the filename with absolute path. If this object contains zero length octet string, then the core file is available in path identified in cseSwCorePath.")
_CseFailNotification_ObjectIdentity = ObjectIdentity
cseFailNotification = _CseFailNotification_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 4, 3)
)
_CseFailNotificationPrefix_ObjectIdentity = ObjectIdentity
cseFailNotificationPrefix = _CseFailNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 4, 3, 0)
)
_CiscoSwFailureNotifControl_ObjectIdentity = ObjectIdentity
ciscoSwFailureNotifControl = _CiscoSwFailureNotifControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 5)
)


class _CiscoSwFailureNotifEnable_Type(TruthValue):
    """Custom type ciscoSwFailureNotifEnable based on TruthValue"""
    defaultValue = 2


_CiscoSwFailureNotifEnable_Type.__name__ = "TruthValue"
_CiscoSwFailureNotifEnable_Object = MibScalar
ciscoSwFailureNotifEnable = _CiscoSwFailureNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 5, 1),
    _CiscoSwFailureNotifEnable_Type()
)
ciscoSwFailureNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoSwFailureNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSwFailureNotifEnable.setDescription("This object is used for administratively enabling/disabling the cseFailSwCoreNotify or cseFailSwCoreNotifyExtended notifications.")
_CiscoSystemSwitchingModeGroup_ObjectIdentity = ObjectIdentity
ciscoSystemSwitchingModeGroup = _CiscoSystemSwitchingModeGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 6)
)


class _CiscoSystemSwitchingModeAdmin_Type(Integer32):
    """Custom type ciscoSystemSwitchingModeAdmin based on Integer32"""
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
        *(("other", 1),
          ("notApplicable", 2),
          ("nexus3000", 3),
          ("nexus9000", 4))
    )


_CiscoSystemSwitchingModeAdmin_Type.__name__ = "Integer32"
_CiscoSystemSwitchingModeAdmin_Object = MibScalar
ciscoSystemSwitchingModeAdmin = _CiscoSystemSwitchingModeAdmin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 6, 1),
    _CiscoSystemSwitchingModeAdmin_Type()
)
ciscoSystemSwitchingModeAdmin.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoSystemSwitchingModeAdmin.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemSwitchingModeAdmin.setDescription("Object to specify system's switching mode. 'other' - any other state not covered by below enumerations 'notApplicable' - switching mode configuration is not applicable for this system 'nexus3000' - system switching mode is configured as Nexus 3000 'nexus9000' - system switching mode is configured as Nexus 9000.")


class _CiscoSystemSwitchingModeOper_Type(Integer32):
    """Custom type ciscoSystemSwitchingModeOper based on Integer32"""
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
        *(("other", 1),
          ("notApplicable", 2),
          ("nexus3000", 3),
          ("nexus9000", 4))
    )


_CiscoSystemSwitchingModeOper_Type.__name__ = "Integer32"
_CiscoSystemSwitchingModeOper_Object = MibScalar
ciscoSystemSwitchingModeOper = _CiscoSystemSwitchingModeOper_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 6, 2),
    _CiscoSystemSwitchingModeOper_Type()
)
ciscoSystemSwitchingModeOper.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoSystemSwitchingModeOper.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemSwitchingModeOper.setDescription("Object indicate system's operational switching mode. 'other' - any other state not covered by below enumerations 'notApplicable' - switching mode configuration is not applicable for this system 'nexus3000' - system is opeerating in Nexus 3000 mode 'nexus9000' - system is opeerating in Nexus 9000 mode.")


class _CiscoSystemSwitchingMode_Type(Integer32):
    """Custom type ciscoSystemSwitchingMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("cutThrough", 1),
          ("storeAndForward", 2))
    )


_CiscoSystemSwitchingMode_Type.__name__ = "Integer32"
_CiscoSystemSwitchingMode_Object = MibScalar
ciscoSystemSwitchingMode = _CiscoSystemSwitchingMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 6, 3),
    _CiscoSystemSwitchingMode_Type()
)
ciscoSystemSwitchingMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoSystemSwitchingMode.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemSwitchingMode.setDescription("Object indicate system's operating switching mode. 'cutThrough' - switch begins forwarding the frame as soon as the switch has read the destination details in the packet header 'storeAndForward' - switch checks each frame for CRC errors before forwarding them to the network. Each frame is stored until the entire frame has been received and checked.")
_CiscoSystemMaintModeGroup_ObjectIdentity = ObjectIdentity
ciscoSystemMaintModeGroup = _CiscoSystemMaintModeGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 7)
)
_CseMaintModeState_Type = CiscoMaintModeState
_CseMaintModeState_Object = MibScalar
cseMaintModeState = _CseMaintModeState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 7, 1),
    _CseMaintModeState_Type()
)
cseMaintModeState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseMaintModeState.setStatus("current")
if mibBuilder.loadTexts:
    cseMaintModeState.setDescription("The maintenance mode operational state for the system.")
_CseMaintModeNotification_ObjectIdentity = ObjectIdentity
cseMaintModeNotification = _CseMaintModeNotification_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 7, 2)
)
_CseMaintModeNotificationPrefix_ObjectIdentity = ObjectIdentity
cseMaintModeNotificationPrefix = _CseMaintModeNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 7, 2, 0)
)
_CiscoSystemMaintModeNotifControl_ObjectIdentity = ObjectIdentity
ciscoSystemMaintModeNotifControl = _CiscoSystemMaintModeNotifControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 8)
)


class _CiscoSystemNormalModeNotifEnable_Type(TruthValue):
    """Custom type ciscoSystemNormalModeNotifEnable based on TruthValue"""
    defaultValue = 2


_CiscoSystemNormalModeNotifEnable_Type.__name__ = "TruthValue"
_CiscoSystemNormalModeNotifEnable_Object = MibScalar
ciscoSystemNormalModeNotifEnable = _CiscoSystemNormalModeNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 8, 1),
    _CiscoSystemNormalModeNotifEnable_Type()
)
ciscoSystemNormalModeNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoSystemNormalModeNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemNormalModeNotifEnable.setDescription("This object is used for administratively enabling/disabling the cseNormalModeChangeNotify.")


class _CiscoSystemMaintModeNotifEnable_Type(TruthValue):
    """Custom type ciscoSystemMaintModeNotifEnable based on TruthValue"""
    defaultValue = 2


_CiscoSystemMaintModeNotifEnable_Type.__name__ = "TruthValue"
_CiscoSystemMaintModeNotifEnable_Object = MibScalar
ciscoSystemMaintModeNotifEnable = _CiscoSystemMaintModeNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 8, 2),
    _CiscoSystemMaintModeNotifEnable_Type()
)
ciscoSystemMaintModeNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoSystemMaintModeNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemMaintModeNotifEnable.setDescription("This object is used for administratively enabling/disabling the cseMaintModeChangeNotify.")
_CiscoSystemReloadGroup_ObjectIdentity = ObjectIdentity
ciscoSystemReloadGroup = _CiscoSystemReloadGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 9)
)
_CseSystemReloadPending_Type = TruthValue
_CseSystemReloadPending_Object = MibScalar
cseSystemReloadPending = _CseSystemReloadPending_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 9, 1),
    _CseSystemReloadPending_Type()
)
cseSystemReloadPending.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cseSystemReloadPending.setStatus("current")
if mibBuilder.loadTexts:
    cseSystemReloadPending.setDescription("This object is used to indicate if a system reload is needed to make feature configuration change effective. The object returns 'true' if a system reload is required; it returns 'false' if no system reload is required.")
_CiscoSystemExtMIBConformance_ObjectIdentity = ObjectIdentity
ciscoSystemExtMIBConformance = _CiscoSystemExtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2)
)
_CiscoSystemExtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSystemExtMIBCompliances = _CiscoSystemExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 1)
)
_CiscoSystemExtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSystemExtMIBGroups = _CiscoSystemExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2)
)

# Managed Objects groups

ciscoSystemExtInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2, 1)
)
ciscoSystemExtInfoGroup.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "cseSysCPUUtilization"),
        ("CISCO-SYSTEM-EXT-MIB", "cseSysMemoryUtilization"),
        ("CISCO-SYSTEM-EXT-MIB", "cseSysConfLastChange"))
)
if mibBuilder.loadTexts:
    ciscoSystemExtInfoGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSystemExtInfoGroup.setDescription("A collection of objects for system information. ciscoSystemExtInfoGroup object is superseded by ciscoSystemExtInfoGroupRev1.")

ciscoSystemExtErrorGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2, 2)
)
ciscoSystemExtErrorGroup.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "cseSnmpErrorCode"),
        ("CISCO-SYSTEM-EXT-MIB", "cseSnmpErrorDescription"))
)
if mibBuilder.loadTexts:
    ciscoSystemExtErrorGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemExtErrorGroup.setDescription("A collection of objects for logging SNMP set error.")

ciscoSystemExtHaGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2, 3)
)
ciscoSystemExtHaGroup.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "cseHaRestartReason"),
        ("CISCO-SYSTEM-EXT-MIB", "cseHaRestartService"),
        ("CISCO-SYSTEM-EXT-MIB", "cseHaRestartStateless"))
)
if mibBuilder.loadTexts:
    ciscoSystemExtHaGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemExtHaGroup.setDescription("A collection of objects for High Availability.")

ciscoSystemExtInfoGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2, 5)
)
ciscoSystemExtInfoGroupRev1.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "cseSysCPUUtilization"),
        ("CISCO-SYSTEM-EXT-MIB", "cseSysMemoryUtilization"),
        ("CISCO-SYSTEM-EXT-MIB", "cseSysConfLastChange"),
        ("CISCO-SYSTEM-EXT-MIB", "cseSysAutoSync"),
        ("CISCO-SYSTEM-EXT-MIB", "cseSysAutoSyncState"))
)
if mibBuilder.loadTexts:
    ciscoSystemExtInfoGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoSystemExtInfoGroupRev1.setDescription("A collection of objects for system information. ciscoSystemExtInfoGroupRev1 object is superseded by ciscoSystemExtInfoGroupRev3.")

ciscoSystemExtInfoGroupOptional = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2, 6)
)
ciscoSystemExtInfoGroupOptional.setObjects(
    ("CISCO-SYSTEM-EXT-MIB", "cseWriteErase")
)
if mibBuilder.loadTexts:
    ciscoSystemExtInfoGroupOptional.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemExtInfoGroupOptional.setDescription("A collection of objects for system information which are optional.")

ciscoSystemExtSwFailureGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2, 7)
)
ciscoSystemExtSwFailureGroup.setObjects(
    ("CISCO-SYSTEM-EXT-MIB", "cseSwCorePath")
)
if mibBuilder.loadTexts:
    ciscoSystemExtSwFailureGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemExtSwFailureGroup.setDescription("A collection of objects for system software failure information which are optional.")

ciscoSystemExtInfoGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2, 8)
)
ciscoSystemExtInfoGroupRev2.setObjects(
    ("CISCO-SYSTEM-EXT-MIB", "cseSysConsolePortStatus")
)
if mibBuilder.loadTexts:
    ciscoSystemExtInfoGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemExtInfoGroupRev2.setDescription("A collection of objects for system information.")

ciscoSystemExtSwFailureGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2, 9)
)
ciscoSystemExtSwFailureGroup2.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "cseSwCoresPID"),
        ("CISCO-SYSTEM-EXT-MIB", "cseSwCoresTimeCreated"),
        ("CISCO-SYSTEM-EXT-MIB", "cseSwCoresSlotNum"))
)
if mibBuilder.loadTexts:
    ciscoSystemExtSwFailureGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemExtSwFailureGroup2.setDescription("A collection of objects for system software failure information which are optional.")

ciscoSystemExtHaGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2, 11)
)
ciscoSystemExtHaGroupRev1.setObjects(
    ("CISCO-SYSTEM-EXT-MIB", "cseHaShutDownReason")
)
if mibBuilder.loadTexts:
    ciscoSystemExtHaGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemExtHaGroupRev1.setDescription("A collection of objects for High Availability.")

ciscoSystemExtInfoTelnetGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2, 12)
)
ciscoSystemExtInfoTelnetGroup.setObjects(
    ("CISCO-SYSTEM-EXT-MIB", "cseSysTelnetServiceActivation")
)
if mibBuilder.loadTexts:
    ciscoSystemExtInfoTelnetGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemExtInfoTelnetGroup.setDescription("A collection of objects related to telnet support to the device.")

ciscoSystemExtSwFailureGroup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2, 14)
)
ciscoSystemExtSwFailureGroup3.setObjects(
    ("CISCO-SYSTEM-EXT-MIB", "cseSwCoresFileName")
)
if mibBuilder.loadTexts:
    ciscoSystemExtSwFailureGroup3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemExtSwFailureGroup3.setDescription("A collection of objects related to the core file.")

ciscoSystemExtSwFailureControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2, 15)
)
ciscoSystemExtSwFailureControlGroup.setObjects(
    ("CISCO-SYSTEM-EXT-MIB", "ciscoSwFailureNotifEnable")
)
if mibBuilder.loadTexts:
    ciscoSystemExtSwFailureControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemExtSwFailureControlGroup.setDescription("This group of objects controls the sending of notifications defined in this MIB module.")

ciscoSystemExtInfoFIPSGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2, 16)
)
ciscoSystemExtInfoFIPSGroup.setObjects(
    ("CISCO-SYSTEM-EXT-MIB", "cseSysFIPSModeActivation")
)
if mibBuilder.loadTexts:
    ciscoSystemExtInfoFIPSGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemExtInfoFIPSGroup.setDescription("A collection of objects related to FIPS support to the device.")

ciscoSystemExtInfoGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2, 17)
)
ciscoSystemExtInfoGroupRev3.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "cseSysCPUUtilization"),
        ("CISCO-SYSTEM-EXT-MIB", "cseSysMemoryUtilization"),
        ("CISCO-SYSTEM-EXT-MIB", "cseSysConfLastChange"),
        ("CISCO-SYSTEM-EXT-MIB", "cseSysAutoSync"),
        ("CISCO-SYSTEM-EXT-MIB", "cseSysAutoSyncState"),
        ("CISCO-SYSTEM-EXT-MIB", "cseSysUpTime"))
)
if mibBuilder.loadTexts:
    ciscoSystemExtInfoGroupRev3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemExtInfoGroupRev3.setDescription("A collection of objects for system information.")

ciscoSystemSwitchingModeObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2, 18)
)
ciscoSystemSwitchingModeObjectsGroup.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "ciscoSystemSwitchingModeAdmin"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemSwitchingModeOper"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemSwitchingMode"))
)
if mibBuilder.loadTexts:
    ciscoSystemSwitchingModeObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemSwitchingModeObjectsGroup.setDescription("A collection of objects to support Switching Mode feature.")

ciscoSystemMaintModeObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2, 19)
)
ciscoSystemMaintModeObjectsGroup.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "cseMaintModeState"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemNormalModeNotifEnable"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemMaintModeNotifEnable"))
)
if mibBuilder.loadTexts:
    ciscoSystemMaintModeObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemMaintModeObjectsGroup.setDescription("A collection of objects to support Maint mode state feature.")

ciscoSystemReloadObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2, 21)
)
ciscoSystemReloadObjectsGroup.setObjects(
    ("CISCO-SYSTEM-EXT-MIB", "cseSystemReloadPending")
)
if mibBuilder.loadTexts:
    ciscoSystemReloadObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSystemReloadObjectsGroup.setDescription("A collection of objects to support system reload.")


# Notification objects

cseHaRestartNotify = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 3, 5, 0, 1)
)
cseHaRestartNotify.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "cseHaRestartReason"),
        ("CISCO-SYSTEM-EXT-MIB", "cseHaRestartService"),
        ("CISCO-SYSTEM-EXT-MIB", "cseHaRestartStateless"))
)
if mibBuilder.loadTexts:
    cseHaRestartNotify.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cseHaRestartNotify.setDescription("A service restart notification is generated whenever a service (or a process) on the 'active' supervisor is restarted.")

cseShutDownNotify = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 3, 5, 0, 2)
)
cseShutDownNotify.setObjects(
    ("CISCO-SYSTEM-EXT-MIB", "cseHaShutDownReason")
)
if mibBuilder.loadTexts:
    cseShutDownNotify.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cseShutDownNotify.setDescription("A system shutdown notification is generated whenever a system is going to shut down. The cseHaShutDownReason, describes the reason as to why the system is going to go down.")

cseFailSwCoreNotify = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 4, 3, 0, 1)
)
if mibBuilder.loadTexts:
    cseFailSwCoreNotify.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cseFailSwCoreNotify.setDescription("A notification is generated whenever a software crash occurs and a core file is generated.")

cseFailSwCoreNotifyExtended = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 4, 3, 0, 2)
)
cseFailSwCoreNotifyExtended.setObjects(
      *(("SNMPv2-MIB", "sysName"),
        ("CISCO-SYSTEM-EXT-MIB", "cseSwCoresFileName"),
        ("CISCO-SYSTEM-EXT-MIB", "cseSwCorePath"),
        ("CISCO-SYSTEM-EXT-MIB", "cseSwCoresPID"))
)
if mibBuilder.loadTexts:
    cseFailSwCoreNotifyExtended.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cseFailSwCoreNotifyExtended.setDescription("A notification is generated whenever a software crash occurs and a core file is generated.")

cseNormalModeChangeNotify = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 7, 2, 0, 1)
)
cseNormalModeChangeNotify.setObjects(
    ("CISCO-SYSTEM-EXT-MIB", "cseMaintModeState")
)
if mibBuilder.loadTexts:
    cseNormalModeChangeNotify.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cseNormalModeChangeNotify.setDescription("A normal mode state change is generated when the system is changed from maintenance mode to normal mode.")

cseMaintModeChangeNotify = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 1, 7, 2, 0, 2)
)
cseMaintModeChangeNotify.setObjects(
    ("CISCO-SYSTEM-EXT-MIB", "cseMaintModeState")
)
if mibBuilder.loadTexts:
    cseMaintModeChangeNotify.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cseMaintModeChangeNotify.setDescription("A maintenance mode state change is generated when the system is changed from normal mode to maintenance mode.")


# Notifications groups

ciscoSystemExtNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2, 4)
)
ciscoSystemExtNotificationGroup.setObjects(
    ("CISCO-SYSTEM-EXT-MIB", "cseHaRestartNotify")
)
if mibBuilder.loadTexts:
    ciscoSystemExtNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSystemExtNotificationGroup.setDescription("A collection of notifications for the High Availability.")

ciscoSystemExtNotificationGroupSup1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2, 10)
)
ciscoSystemExtNotificationGroupSup1.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "cseShutDownNotify"),
        ("CISCO-SYSTEM-EXT-MIB", "cseFailSwCoreNotify"))
)
if mibBuilder.loadTexts:
    ciscoSystemExtNotificationGroupSup1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSystemExtNotificationGroupSup1.setDescription("A collection of notifications for the system MIB.")

ciscoSystemExtNotificationGroupSup2 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2, 13)
)
ciscoSystemExtNotificationGroupSup2.setObjects(
    ("CISCO-SYSTEM-EXT-MIB", "cseFailSwCoreNotifyExtended")
)
if mibBuilder.loadTexts:
    ciscoSystemExtNotificationGroupSup2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSystemExtNotificationGroupSup2.setDescription("A collection of notification related to core file creation.")

ciscoSystemMaintModeNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 2, 20)
)
ciscoSystemMaintModeNotificationGroup.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "cseNormalModeChangeNotify"),
        ("CISCO-SYSTEM-EXT-MIB", "cseMaintModeChangeNotify"))
)
if mibBuilder.loadTexts:
    ciscoSystemMaintModeNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSystemMaintModeNotificationGroup.setDescription("A collection of notification related to core file creation.")


# Agent capabilities


# Module compliance

ciscoSystemExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 1, 1)
)
ciscoSystemExtMIBCompliance.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtErrorGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtHaGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoSystemExtMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSystemExtMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-SYTEM-EXT-MIB.")

ciscoSystemExtMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 1, 2)
)
ciscoSystemExtMIBComplianceRev1.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupRev1"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtErrorGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtHaGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoSystemExtMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSystemExtMIBComplianceRev1.setDescription("The compliance statement for entities which implement the CISCO-SYTEM-EXT-MIB.")

ciscoSystemExtMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 1, 3)
)
ciscoSystemExtMIBComplianceRev2.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupRev1"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtErrorGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtHaGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtNotificationGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupOptional"))
)
if mibBuilder.loadTexts:
    ciscoSystemExtMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSystemExtMIBComplianceRev2.setDescription("The compliance statement for entities which implement the CISCO-SYTEM-EXT-MIB.")

ciscoSystemExtMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 1, 4)
)
ciscoSystemExtMIBComplianceRev3.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupRev1"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtErrorGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtHaGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtNotificationGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupOptional"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtSwFailureGroup"))
)
if mibBuilder.loadTexts:
    ciscoSystemExtMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSystemExtMIBComplianceRev3.setDescription("The compliance statement for entities which implement the CISCO-SYTEM-EXT-MIB.")

ciscoSystemExtMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 1, 5)
)
ciscoSystemExtMIBComplianceRev4.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupRev1"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupRev2"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtErrorGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtHaGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtNotificationGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtNotificationGroupSup1"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtHaGroupRev1"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupOptional"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtSwFailureGroup"))
)
if mibBuilder.loadTexts:
    ciscoSystemExtMIBComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSystemExtMIBComplianceRev4.setDescription("The compliance statement for entities which implement the CISCO-SYTEM-EXT-MIB.")

ciscoSystemExtMIBComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 1, 6)
)
ciscoSystemExtMIBComplianceRev5.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupRev1"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupRev2"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtErrorGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtHaGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtNotificationGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtNotificationGroupSup1"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtHaGroupRev1"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupOptional"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtSwFailureGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtSwFailureGroup2"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoTelnetGroup"))
)
if mibBuilder.loadTexts:
    ciscoSystemExtMIBComplianceRev5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSystemExtMIBComplianceRev5.setDescription("The compliance statement for entities which implement the CISCO-SYTEM-EXT-MIB.")

ciscoSystemExtMIBComplianceRev6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 1, 7)
)
ciscoSystemExtMIBComplianceRev6.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupRev1"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupRev2"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtErrorGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtHaGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtNotificationGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtHaGroupRev1"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupOptional"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtSwFailureGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtSwFailureGroup2"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoTelnetGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtSwFailureGroup3"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtNotificationGroupSup2"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtNotificationGroupSup1"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtSwFailureControlGroup"))
)
if mibBuilder.loadTexts:
    ciscoSystemExtMIBComplianceRev6.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSystemExtMIBComplianceRev6.setDescription("The compliance statement for entities which implement the CISCO-SYTEM-EXT-MIB.")

ciscoSystemExtMIBComplianceRev7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 1, 8)
)
ciscoSystemExtMIBComplianceRev7.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupRev1"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupRev2"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtErrorGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtHaGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtNotificationGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtNotificationGroupSup1"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtHaGroupRev1"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupOptional"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtSwFailureGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtSwFailureGroup2"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoTelnetGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoFIPSGroup"))
)
if mibBuilder.loadTexts:
    ciscoSystemExtMIBComplianceRev7.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSystemExtMIBComplianceRev7.setDescription("The compliance statement for entities which implement the CISCO-SYTEM-EXT-MIB.")

ciscoSystemExtMIBComplianceRev8 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 1, 9)
)
ciscoSystemExtMIBComplianceRev8.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupRev3"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupRev2"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtErrorGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtHaGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtNotificationGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtNotificationGroupSup1"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtHaGroupRev1"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupOptional"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtSwFailureGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtSwFailureGroup2"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoTelnetGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoFIPSGroup"))
)
if mibBuilder.loadTexts:
    ciscoSystemExtMIBComplianceRev8.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSystemExtMIBComplianceRev8.setDescription("The compliance statement for entities which implement the CISCO-SYTEM-EXT-MIB.")

ciscoSystemExtMIBComplianceRev9 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 1, 11)
)
ciscoSystemExtMIBComplianceRev9.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupRev3"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupRev2"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtErrorGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtHaGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtNotificationGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtNotificationGroupSup1"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtHaGroupRev1"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupOptional"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtSwFailureGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtSwFailureGroup2"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoTelnetGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoFIPSGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemSwitchingModeObjectsGroup"))
)
if mibBuilder.loadTexts:
    ciscoSystemExtMIBComplianceRev9.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSystemExtMIBComplianceRev9.setDescription("The compliance statement for entities which implement the CISCO-SYTEM-EXT-MIB.")

ciscoSystemExtMIBComplianceRev10 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 305, 2, 1, 12)
)
ciscoSystemExtMIBComplianceRev10.setObjects(
      *(("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupRev3"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupRev2"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtErrorGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtHaGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtNotificationGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtNotificationGroupSup1"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtHaGroupRev1"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoGroupOptional"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtSwFailureGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtSwFailureGroup2"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoTelnetGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemExtInfoFIPSGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemSwitchingModeObjectsGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemMaintModeObjectsGroup"),
        ("CISCO-SYSTEM-EXT-MIB", "ciscoSystemMaintModeNotificationGroup"))
)
if mibBuilder.loadTexts:
    ciscoSystemExtMIBComplianceRev10.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSystemExtMIBComplianceRev10.setDescription("The compliance statement for entities which implement the CISCO-SYTEM-EXT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SYSTEM-EXT-MIB",
    **{"CseHaRestartReason": CseHaRestartReason,
       "CiscoMaintModeState": CiscoMaintModeState,
       "ciscoSystemExtMIB": ciscoSystemExtMIB,
       "ciscoSystemExtMIBNotifsPrefix": ciscoSystemExtMIBNotifsPrefix,
       "ciscoSystemExtMIBObjects": ciscoSystemExtMIBObjects,
       "ciscoSysInfoGroup": ciscoSysInfoGroup,
       "cseSysCPUUtilization": cseSysCPUUtilization,
       "cseSysMemoryUtilization": cseSysMemoryUtilization,
       "cseSysConfLastChange": cseSysConfLastChange,
       "cseSysAutoSync": cseSysAutoSync,
       "cseSysAutoSyncState": cseSysAutoSyncState,
       "cseWriteErase": cseWriteErase,
       "cseSysConsolePortStatus": cseSysConsolePortStatus,
       "cseSysTelnetServiceActivation": cseSysTelnetServiceActivation,
       "cseSysFIPSModeActivation": cseSysFIPSModeActivation,
       "cseSysUpTime": cseSysUpTime,
       "ciscoSysErrorGroup": ciscoSysErrorGroup,
       "cseSnmpErrorTable": cseSnmpErrorTable,
       "cseSnmpErrorEntry": cseSnmpErrorEntry,
       "cseSnmpErrorAddressType": cseSnmpErrorAddressType,
       "cseSnmpErrorAddress": cseSnmpErrorAddress,
       "cseSnmpErrorRequestId": cseSnmpErrorRequestId,
       "cseSnmpErrorCode": cseSnmpErrorCode,
       "cseSnmpErrorDescription": cseSnmpErrorDescription,
       "ciscoHaGroup": ciscoHaGroup,
       "cseHaRestartReason": cseHaRestartReason,
       "cseHaRestartStateless": cseHaRestartStateless,
       "cseHaRestartService": cseHaRestartService,
       "cseHaNotification": cseHaNotification,
       "cseHaNotificationPrefix": cseHaNotificationPrefix,
       "cseHaRestartNotify": cseHaRestartNotify,
       "cseShutDownNotify": cseShutDownNotify,
       "cseHaShutDownReason": cseHaShutDownReason,
       "ciscoSwFailureGroup": ciscoSwFailureGroup,
       "cseSwCorePath": cseSwCorePath,
       "cseSwCoresTable": cseSwCoresTable,
       "cseSwCoresEntry": cseSwCoresEntry,
       "cseSwCoresModule": cseSwCoresModule,
       "cseSwCoresProcName": cseSwCoresProcName,
       "cseSwCoresInstance": cseSwCoresInstance,
       "cseSwCoresPID": cseSwCoresPID,
       "cseSwCoresTimeCreated": cseSwCoresTimeCreated,
       "cseSwCoresSlotNum": cseSwCoresSlotNum,
       "cseSwCoresFileName": cseSwCoresFileName,
       "cseFailNotification": cseFailNotification,
       "cseFailNotificationPrefix": cseFailNotificationPrefix,
       "cseFailSwCoreNotify": cseFailSwCoreNotify,
       "cseFailSwCoreNotifyExtended": cseFailSwCoreNotifyExtended,
       "ciscoSwFailureNotifControl": ciscoSwFailureNotifControl,
       "ciscoSwFailureNotifEnable": ciscoSwFailureNotifEnable,
       "ciscoSystemSwitchingModeGroup": ciscoSystemSwitchingModeGroup,
       "ciscoSystemSwitchingModeAdmin": ciscoSystemSwitchingModeAdmin,
       "ciscoSystemSwitchingModeOper": ciscoSystemSwitchingModeOper,
       "ciscoSystemSwitchingMode": ciscoSystemSwitchingMode,
       "ciscoSystemMaintModeGroup": ciscoSystemMaintModeGroup,
       "cseMaintModeState": cseMaintModeState,
       "cseMaintModeNotification": cseMaintModeNotification,
       "cseMaintModeNotificationPrefix": cseMaintModeNotificationPrefix,
       "cseNormalModeChangeNotify": cseNormalModeChangeNotify,
       "cseMaintModeChangeNotify": cseMaintModeChangeNotify,
       "ciscoSystemMaintModeNotifControl": ciscoSystemMaintModeNotifControl,
       "ciscoSystemNormalModeNotifEnable": ciscoSystemNormalModeNotifEnable,
       "ciscoSystemMaintModeNotifEnable": ciscoSystemMaintModeNotifEnable,
       "ciscoSystemReloadGroup": ciscoSystemReloadGroup,
       "cseSystemReloadPending": cseSystemReloadPending,
       "ciscoSystemExtMIBConformance": ciscoSystemExtMIBConformance,
       "ciscoSystemExtMIBCompliances": ciscoSystemExtMIBCompliances,
       "ciscoSystemExtMIBCompliance": ciscoSystemExtMIBCompliance,
       "ciscoSystemExtMIBComplianceRev1": ciscoSystemExtMIBComplianceRev1,
       "ciscoSystemExtMIBComplianceRev2": ciscoSystemExtMIBComplianceRev2,
       "ciscoSystemExtMIBComplianceRev3": ciscoSystemExtMIBComplianceRev3,
       "ciscoSystemExtMIBComplianceRev4": ciscoSystemExtMIBComplianceRev4,
       "ciscoSystemExtMIBComplianceRev5": ciscoSystemExtMIBComplianceRev5,
       "ciscoSystemExtMIBComplianceRev6": ciscoSystemExtMIBComplianceRev6,
       "ciscoSystemExtMIBComplianceRev7": ciscoSystemExtMIBComplianceRev7,
       "ciscoSystemExtMIBComplianceRev8": ciscoSystemExtMIBComplianceRev8,
       "ciscoSystemExtMIBComplianceRev9": ciscoSystemExtMIBComplianceRev9,
       "ciscoSystemExtMIBComplianceRev10": ciscoSystemExtMIBComplianceRev10,
       "ciscoSystemExtMIBGroups": ciscoSystemExtMIBGroups,
       "ciscoSystemExtInfoGroup": ciscoSystemExtInfoGroup,
       "ciscoSystemExtErrorGroup": ciscoSystemExtErrorGroup,
       "ciscoSystemExtHaGroup": ciscoSystemExtHaGroup,
       "ciscoSystemExtNotificationGroup": ciscoSystemExtNotificationGroup,
       "ciscoSystemExtInfoGroupRev1": ciscoSystemExtInfoGroupRev1,
       "ciscoSystemExtInfoGroupOptional": ciscoSystemExtInfoGroupOptional,
       "ciscoSystemExtSwFailureGroup": ciscoSystemExtSwFailureGroup,
       "ciscoSystemExtInfoGroupRev2": ciscoSystemExtInfoGroupRev2,
       "ciscoSystemExtSwFailureGroup2": ciscoSystemExtSwFailureGroup2,
       "ciscoSystemExtNotificationGroupSup1": ciscoSystemExtNotificationGroupSup1,
       "ciscoSystemExtHaGroupRev1": ciscoSystemExtHaGroupRev1,
       "ciscoSystemExtInfoTelnetGroup": ciscoSystemExtInfoTelnetGroup,
       "ciscoSystemExtNotificationGroupSup2": ciscoSystemExtNotificationGroupSup2,
       "ciscoSystemExtSwFailureGroup3": ciscoSystemExtSwFailureGroup3,
       "ciscoSystemExtSwFailureControlGroup": ciscoSystemExtSwFailureControlGroup,
       "ciscoSystemExtInfoFIPSGroup": ciscoSystemExtInfoFIPSGroup,
       "ciscoSystemExtInfoGroupRev3": ciscoSystemExtInfoGroupRev3,
       "ciscoSystemSwitchingModeObjectsGroup": ciscoSystemSwitchingModeObjectsGroup,
       "ciscoSystemMaintModeObjectsGroup": ciscoSystemMaintModeObjectsGroup,
       "ciscoSystemMaintModeNotificationGroup": ciscoSystemMaintModeNotificationGroup,
       "ciscoSystemReloadObjectsGroup": ciscoSystemReloadObjectsGroup}
)
