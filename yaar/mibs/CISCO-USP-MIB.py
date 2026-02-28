# SNMP MIB module (CISCO-USP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-USP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:11:06 2026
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

(DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoUspMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 827)
)
if mibBuilder.loadTexts:
    ciscoUspMIB.setRevisions(
        ("2015-07-20 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoUspMIB.setLastUpdated("201802280000Z")
if mibBuilder.loadTexts:
    ciscoUspMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoUspMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cusp@cisco.com")
if mibBuilder.loadTexts:
    ciscoUspMIB.setDescription("The MIB Module for the management of the Cisco Unified SIP Proxy (CUSP) service. CUSP is a Session Initiation Protocol (SIP) proxy server that helps enterprises aggregate their SIP elements into a centralized architecture in order to simplify and improve the flexibility of their network. MIB has OID's to monitor CUSP specific info like Server Group, Calls Per Second (CPS), Total Calls, Failed Calls, Dropped Calls, License, Up time CPU and Memory info and also traps on Server group elements, CPU and Memory threshold exceed, License exceed, Back up , process going down, Extensive logging and connection.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoUspMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoUspMIBNotifs = _CiscoUspMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 0)
)
_CiscoUspMIBObjects_ObjectIdentity = ObjectIdentity
ciscoUspMIBObjects = _CiscoUspMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1)
)
_CuspScalar_ObjectIdentity = ObjectIdentity
cuspScalar = _CuspScalar_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1)
)
_CuspLastCounterResetTime_Type = DateAndTime
_CuspLastCounterResetTime_Object = MibScalar
cuspLastCounterResetTime = _CuspLastCounterResetTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 1),
    _CuspLastCounterResetTime_Type()
)
cuspLastCounterResetTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspLastCounterResetTime.setStatus("current")
if mibBuilder.loadTexts:
    cuspLastCounterResetTime.setDescription("This object gives the time stamp in date and time when the call counter was last reset. All counters related to calls, CPS and messages would be reset when counter is reset.")


class _CuspSystemState_Type(Integer32):
    """Custom type cuspSystemState based on Integer32"""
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


_CuspSystemState_Type.__name__ = "Integer32"
_CuspSystemState_Object = MibScalar
cuspSystemState = _CuspSystemState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 2),
    _CuspSystemState_Type()
)
cuspSystemState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspSystemState.setStatus("current")
if mibBuilder.loadTexts:
    cuspSystemState.setDescription("This object gives the CUSP system state. 'up' - System is up. 'down' - System is either offline or going down.")
_CuspSystemUpTime_Type = TimeStamp
_CuspSystemUpTime_Object = MibScalar
cuspSystemUpTime = _CuspSystemUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 3),
    _CuspSystemUpTime_Type()
)
cuspSystemUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspSystemUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cuspSystemUpTime.setDescription("This object gives the CUSP system up time information.")


class _CuspLicenseLimit_Type(Unsigned32):
    """Custom type cuspLicenseLimit based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 10000),
    )


_CuspLicenseLimit_Type.__name__ = "Unsigned32"
_CuspLicenseLimit_Object = MibScalar
cuspLicenseLimit = _CuspLicenseLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 4),
    _CuspLicenseLimit_Type()
)
cuspLicenseLimit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspLicenseLimit.setStatus("current")
if mibBuilder.loadTexts:
    cuspLicenseLimit.setUnits("CPS")
if mibBuilder.loadTexts:
    cuspLicenseLimit.setDescription("This object gives the maximum licensed CPS limit value. Calls will be rejected if the license limit is exceeded.")


class _CuspLicenseState_Type(Integer32):
    """Custom type cuspLicenseState based on Integer32"""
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
              12)
        )
    )
    namedValues = NamedValues(
        *(("waiting", 1),
          ("overage", 2),
          ("outofcompliance", 3),
          ("notapplicable", 4),
          ("invalidtag", 5),
          ("invalid", 6),
          ("init", 7),
          ("incompliance", 8),
          ("evalexpired", 9),
          ("eval", 10),
          ("disabled", 11),
          ("authorizedperiodexpired", 12))
    )


_CuspLicenseState_Type.__name__ = "Integer32"
_CuspLicenseState_Object = MibScalar
cuspLicenseState = _CuspLicenseState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 5),
    _CuspLicenseState_Type()
)
cuspLicenseState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspLicenseState.setStatus("current")
if mibBuilder.loadTexts:
    cuspLicenseState.setDescription("This object gives the current license state of the CUSP. 'waiting' - The initial state after an entitlement request while waiting for the authorization request response. 'overage' - The entitlement is in overage. 'outofcompliance' - Requested entitlement is more than the available count. All calls will be rejected. 'notapplicable' - Enforcement mode is not applicable. 'invalidtag' - The entitlement tag is invalid. 'invalid' - Error condition state. 'init' - The initial state after the instance is created but before the entitlement is requested with. 'incompliance' - License registration and entitlement succeeded. 'evalexpired' - Evaluation period has expired. 'eval' - CUSP is using the evaluation period for this entitlement. 'disabled' - Smart Licensing has been deactivated or disabled. 'authorizedperiodexpired' - The authorized period has expired.")


class _CuspSmartAgentState_Type(Integer32):
    """Custom type cuspSmartAgentState based on Integer32"""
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("unconfigured", 1),
          ("unidentified", 2),
          ("evalexpired", 3),
          ("registered", 4),
          ("outofcomplaince", 5),
          ("authorized", 6),
          ("authorizationexpiry", 7),
          ("transient", 8))
    )


_CuspSmartAgentState_Type.__name__ = "Integer32"
_CuspSmartAgentState_Object = MibScalar
cuspSmartAgentState = _CuspSmartAgentState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 6),
    _CuspSmartAgentState_Type()
)
cuspSmartAgentState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspSmartAgentState.setStatus("current")
if mibBuilder.loadTexts:
    cuspSmartAgentState.setDescription("This object gives the current license state of the Smart License Agent. 'unconfigured' - Smart licensing agent is not enabled and and all calls will be rejected in this state. 'unidentified' - Smart licensing is enabled and entitlement information is sent to the agent. Calls will be allowed in this state. 'evalexpired' - Smart agent will move to this state when evaluation period expires. All calls will be rejected in this state. 'transient' - Smart agent is in transient state. 'registered' - CUSP registered with the cloud server but license not yet authorized. 'outofcompliance' - Requested entitlement is more than the available count. All calls will be rejected. 'authorized' - License registration and entitlement succeeded. 'authorizationexpiry' - Renew request failed for more than 90 days. All calls will be rejected.")
_CuspConfiguredMemory_Type = Unsigned32
_CuspConfiguredMemory_Object = MibScalar
cuspConfiguredMemory = _CuspConfiguredMemory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 7),
    _CuspConfiguredMemory_Type()
)
cuspConfiguredMemory.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspConfiguredMemory.setStatus("current")
if mibBuilder.loadTexts:
    cuspConfiguredMemory.setUnits("MegaByte")
if mibBuilder.loadTexts:
    cuspConfiguredMemory.setDescription("This object gives the total memory (RAM) in MB(MegaByte) configured on CUSP.")
_CuspMemoryUsed_Type = Unsigned32
_CuspMemoryUsed_Object = MibScalar
cuspMemoryUsed = _CuspMemoryUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 8),
    _CuspMemoryUsed_Type()
)
cuspMemoryUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspMemoryUsed.setStatus("current")
if mibBuilder.loadTexts:
    cuspMemoryUsed.setUnits("MegaByte")
if mibBuilder.loadTexts:
    cuspMemoryUsed.setDescription("This object gives the CUSP current memory (RAM) usage information in MB (MegaByte).")
_CuspDiskSpaceUsed_Type = Integer32
_CuspDiskSpaceUsed_Object = MibScalar
cuspDiskSpaceUsed = _CuspDiskSpaceUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 9),
    _CuspDiskSpaceUsed_Type()
)
cuspDiskSpaceUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspDiskSpaceUsed.setStatus("current")
if mibBuilder.loadTexts:
    cuspDiskSpaceUsed.setDescription("This object gives the current disk utilization of CUSP in MB (Mega Byte).")
_CuspCallStats_ObjectIdentity = ObjectIdentity
cuspCallStats = _CuspCallStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 10)
)
_CuspTotalCalls_Type = Counter32
_CuspTotalCalls_Object = MibScalar
cuspTotalCalls = _CuspTotalCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 10, 1),
    _CuspTotalCalls_Type()
)
cuspTotalCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspTotalCalls.setStatus("current")
if mibBuilder.loadTexts:
    cuspTotalCalls.setDescription("This object gives the total number of calls since the last counter reset.")
_CuspTotalFailedCalls_Type = Counter32
_CuspTotalFailedCalls_Object = MibScalar
cuspTotalFailedCalls = _CuspTotalFailedCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 10, 2),
    _CuspTotalFailedCalls_Type()
)
cuspTotalFailedCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspTotalFailedCalls.setStatus("current")
if mibBuilder.loadTexts:
    cuspTotalFailedCalls.setDescription("This object gives the total number of failed calls since last counter reset.")
_CuspCPS_Type = Unsigned32
_CuspCPS_Object = MibScalar
cuspCPS = _CuspCPS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 10, 3),
    _CuspCPS_Type()
)
cuspCPS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspCPS.setStatus("current")
if mibBuilder.loadTexts:
    cuspCPS.setUnits("CPS")
if mibBuilder.loadTexts:
    cuspCPS.setDescription("This object gives the current running Calls Per Second (CPS) information.")
_CuspAvgCPSOneMin_Type = Unsigned32
_CuspAvgCPSOneMin_Object = MibScalar
cuspAvgCPSOneMin = _CuspAvgCPSOneMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 10, 4),
    _CuspAvgCPSOneMin_Type()
)
cuspAvgCPSOneMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspAvgCPSOneMin.setStatus("current")
if mibBuilder.loadTexts:
    cuspAvgCPSOneMin.setUnits("CPS")
if mibBuilder.loadTexts:
    cuspAvgCPSOneMin.setDescription("This object gives the average CPS (Calls Per Second) in the last one minute.")
_CuspMaxCPSOneMin_Type = Unsigned32
_CuspMaxCPSOneMin_Object = MibScalar
cuspMaxCPSOneMin = _CuspMaxCPSOneMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 10, 5),
    _CuspMaxCPSOneMin_Type()
)
cuspMaxCPSOneMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspMaxCPSOneMin.setStatus("current")
if mibBuilder.loadTexts:
    cuspMaxCPSOneMin.setUnits("CPS")
if mibBuilder.loadTexts:
    cuspMaxCPSOneMin.setDescription("This object gives the Maximum value of CPS (Calls Per Second) in the last one minute.")
_CuspDroppedCallsOneSec_Type = Unsigned32
_CuspDroppedCallsOneSec_Object = MibScalar
cuspDroppedCallsOneSec = _CuspDroppedCallsOneSec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 10, 6),
    _CuspDroppedCallsOneSec_Type()
)
cuspDroppedCallsOneSec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspDroppedCallsOneSec.setStatus("current")
if mibBuilder.loadTexts:
    cuspDroppedCallsOneSec.setDescription("This object gives the count on number of calls dropped in the last one second.")
_CuspAvgDroppedCPSOneMin_Type = Unsigned32
_CuspAvgDroppedCPSOneMin_Object = MibScalar
cuspAvgDroppedCPSOneMin = _CuspAvgDroppedCPSOneMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 10, 7),
    _CuspAvgDroppedCPSOneMin_Type()
)
cuspAvgDroppedCPSOneMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspAvgDroppedCPSOneMin.setStatus("current")
if mibBuilder.loadTexts:
    cuspAvgDroppedCPSOneMin.setDescription("This object gives the average of 'dropped calls per second' in the last one minute.")
_CuspMaxDroppedCPSOneMin_Type = Unsigned32
_CuspMaxDroppedCPSOneMin_Object = MibScalar
cuspMaxDroppedCPSOneMin = _CuspMaxDroppedCPSOneMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 10, 8),
    _CuspMaxDroppedCPSOneMin_Type()
)
cuspMaxDroppedCPSOneMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspMaxDroppedCPSOneMin.setStatus("current")
if mibBuilder.loadTexts:
    cuspMaxDroppedCPSOneMin.setDescription("This object gives the Maximum of 'dropped calls per second' in the last one minute.")
_CuspCallsRoutedOneSec_Type = Unsigned32
_CuspCallsRoutedOneSec_Object = MibScalar
cuspCallsRoutedOneSec = _CuspCallsRoutedOneSec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 10, 9),
    _CuspCallsRoutedOneSec_Type()
)
cuspCallsRoutedOneSec.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspCallsRoutedOneSec.setStatus("current")
if mibBuilder.loadTexts:
    cuspCallsRoutedOneSec.setDescription("This object gives the number of calls routed through CUSP in last one second.")
_CuspAvgCallsRoutedOneMin_Type = Unsigned32
_CuspAvgCallsRoutedOneMin_Object = MibScalar
cuspAvgCallsRoutedOneMin = _CuspAvgCallsRoutedOneMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 10, 10),
    _CuspAvgCallsRoutedOneMin_Type()
)
cuspAvgCallsRoutedOneMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspAvgCallsRoutedOneMin.setStatus("current")
if mibBuilder.loadTexts:
    cuspAvgCallsRoutedOneMin.setDescription("This object gives the average of 'calls routed per second' in last one minute.")
_CuspMaxCallsRoutedOneMin_Type = Unsigned32
_CuspMaxCallsRoutedOneMin_Object = MibScalar
cuspMaxCallsRoutedOneMin = _CuspMaxCallsRoutedOneMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 10, 11),
    _CuspMaxCallsRoutedOneMin_Type()
)
cuspMaxCallsRoutedOneMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspMaxCallsRoutedOneMin.setStatus("current")
if mibBuilder.loadTexts:
    cuspMaxCallsRoutedOneMin.setDescription("This object gives the maximum of 'calls routed per second' in the last one minute.")
_CuspCallsDroppedExceedingLicense_Type = Unsigned32
_CuspCallsDroppedExceedingLicense_Object = MibScalar
cuspCallsDroppedExceedingLicense = _CuspCallsDroppedExceedingLicense_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 10, 12),
    _CuspCallsDroppedExceedingLicense_Type()
)
cuspCallsDroppedExceedingLicense.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspCallsDroppedExceedingLicense.setStatus("current")
if mibBuilder.loadTexts:
    cuspCallsDroppedExceedingLicense.setUnits("CPS")
if mibBuilder.loadTexts:
    cuspCallsDroppedExceedingLicense.setDescription("This object gives the total calls dropped due to exceeding license limit.")
_CuspMessageStats_ObjectIdentity = ObjectIdentity
cuspMessageStats = _CuspMessageStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 11)
)
_CuspStrayMessageCount_Type = Unsigned32
_CuspStrayMessageCount_Object = MibScalar
cuspStrayMessageCount = _CuspStrayMessageCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 11, 1),
    _CuspStrayMessageCount_Type()
)
cuspStrayMessageCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspStrayMessageCount.setStatus("current")
if mibBuilder.loadTexts:
    cuspStrayMessageCount.setUnits("Messages")
if mibBuilder.loadTexts:
    cuspStrayMessageCount.setDescription("This object gives the number of stray messages information. Stray messages are messages for which CUSP doesn't have a transaction.")
_CuspNoOfMessagesRecieved_Type = Unsigned32
_CuspNoOfMessagesRecieved_Object = MibScalar
cuspNoOfMessagesRecieved = _CuspNoOfMessagesRecieved_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 11, 2),
    _CuspNoOfMessagesRecieved_Type()
)
cuspNoOfMessagesRecieved.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspNoOfMessagesRecieved.setStatus("current")
if mibBuilder.loadTexts:
    cuspNoOfMessagesRecieved.setDescription("This object gives the total number of messages received.")
_CuspThresholdValues_ObjectIdentity = ObjectIdentity
cuspThresholdValues = _CuspThresholdValues_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 12)
)


class _CuspDiskSpaceThresholdValue_Type(Integer32):
    """Custom type cuspDiskSpaceThresholdValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CuspDiskSpaceThresholdValue_Type.__name__ = "Integer32"
_CuspDiskSpaceThresholdValue_Object = MibScalar
cuspDiskSpaceThresholdValue = _CuspDiskSpaceThresholdValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 12, 1),
    _CuspDiskSpaceThresholdValue_Type()
)
cuspDiskSpaceThresholdValue.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cuspDiskSpaceThresholdValue.setStatus("current")
if mibBuilder.loadTexts:
    cuspDiskSpaceThresholdValue.setDescription("The percentage threshold value configured by the user. If the percentage disk space utilization exceeds this limit then cuspDiskSpaceThresholdAlert notification is sent.")


class _CuspMemoryThresholdValue_Type(Integer32):
    """Custom type cuspMemoryThresholdValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_CuspMemoryThresholdValue_Type.__name__ = "Integer32"
_CuspMemoryThresholdValue_Object = MibScalar
cuspMemoryThresholdValue = _CuspMemoryThresholdValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 1, 12, 2),
    _CuspMemoryThresholdValue_Type()
)
cuspMemoryThresholdValue.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cuspMemoryThresholdValue.setStatus("current")
if mibBuilder.loadTexts:
    cuspMemoryThresholdValue.setDescription("The percentage threshold value configured by the user. If the percentage memory utilization exceeds this limit then cuspMemoryThresholdAlert notification is sent.")
_CuspTable_ObjectIdentity = ObjectIdentity
cuspTable = _CuspTable_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 2)
)
_CuspServerGroupTable_Object = MibTable
cuspServerGroupTable = _CuspServerGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cuspServerGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cuspServerGroupTable.setDescription("A list of Server Groups. Server groups define the elements with which the Cisco Unified SIP Proxy system interacts for each network.")
_CuspServerGroupEntry_Object = MibTableRow
cuspServerGroupEntry = _CuspServerGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 2, 1, 1)
)
cuspServerGroupEntry.setIndexNames(
    (0, "CISCO-USP-MIB", "cuspServerGroupIndex"),
)
if mibBuilder.loadTexts:
    cuspServerGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cuspServerGroupEntry.setDescription("An entry (conceptual row) in the ServerGroup Table.")
_CuspServerGroupIndex_Type = Unsigned32
_CuspServerGroupIndex_Object = MibTableColumn
cuspServerGroupIndex = _CuspServerGroupIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 2, 1, 1, 1),
    _CuspServerGroupIndex_Type()
)
cuspServerGroupIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cuspServerGroupIndex.setStatus("current")
if mibBuilder.loadTexts:
    cuspServerGroupIndex.setDescription("A unique value, greater than zero, for each server group.")
_CuspServerGroupName_Type = OctetString
_CuspServerGroupName_Object = MibTableColumn
cuspServerGroupName = _CuspServerGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 2, 1, 1, 2),
    _CuspServerGroupName_Type()
)
cuspServerGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspServerGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cuspServerGroupName.setDescription("This object gives the name of the server group.")
_CuspServerGroupNetwork_Type = OctetString
_CuspServerGroupNetwork_Object = MibTableColumn
cuspServerGroupNetwork = _CuspServerGroupNetwork_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 2, 1, 1, 3),
    _CuspServerGroupNetwork_Type()
)
cuspServerGroupNetwork.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspServerGroupNetwork.setStatus("current")
if mibBuilder.loadTexts:
    cuspServerGroupNetwork.setDescription("This object gives the network name to which the server group belongs.")


class _CuspServerGroupStatus_Type(Integer32):
    """Custom type cuspServerGroupStatus based on Integer32"""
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
          ("partialdown", 2),
          ("down", 3))
    )


_CuspServerGroupStatus_Type.__name__ = "Integer32"
_CuspServerGroupStatus_Object = MibTableColumn
cuspServerGroupStatus = _CuspServerGroupStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 2, 1, 1, 4),
    _CuspServerGroupStatus_Type()
)
cuspServerGroupStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspServerGroupStatus.setStatus("current")
if mibBuilder.loadTexts:
    cuspServerGroupStatus.setDescription("This object gives the Server group status as up/partialdown/down. up - All the elements in the server group are up. partialdown - At least one element in the server group is down. down - All the elements in the server group are down.")
_CuspServerGroupPingStatus_Type = TruthValue
_CuspServerGroupPingStatus_Object = MibTableColumn
cuspServerGroupPingStatus = _CuspServerGroupPingStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 2, 1, 1, 5),
    _CuspServerGroupPingStatus_Type()
)
cuspServerGroupPingStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspServerGroupPingStatus.setStatus("current")
if mibBuilder.loadTexts:
    cuspServerGroupPingStatus.setDescription("This object gives server group ping status. true - Ping is enabled. false - Ping is disabled.")


class _CuspServerGroupLBType_Type(Integer32):
    """Custom type cuspServerGroupLBType based on Integer32"""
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
        *(("global", 1),
          ("highestq", 2),
          ("requesturi", 3),
          ("callid", 4),
          ("touri", 5),
          ("weight", 6))
    )


_CuspServerGroupLBType_Type.__name__ = "Integer32"
_CuspServerGroupLBType_Object = MibTableColumn
cuspServerGroupLBType = _CuspServerGroupLBType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 2, 1, 1, 6),
    _CuspServerGroupLBType_Type()
)
cuspServerGroupLBType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspServerGroupLBType.setStatus("current")
if mibBuilder.loadTexts:
    cuspServerGroupLBType.setDescription("This object gives the load balancing algorithm for the server group. global - Uses global load balance algorithm. highestq - Uses highestq algorithm where in CUSP picks the first available element with the higest q-value. requesturi - Hash algorithm is on Request-URI. callid - Hash algorithm is on Call-ID. touri - Hash algorithm is on To URI. weight - Uses weight-based scheme.")
_CuspElementTable_Object = MibTable
cuspElementTable = _CuspElementTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cuspElementTable.setStatus("current")
if mibBuilder.loadTexts:
    cuspElementTable.setDescription("A list of elements in a server group table. Also gives information on status(up/down) of the element, its Q value, weight and transport type.")
_CuspElementEntry_Object = MibTableRow
cuspElementEntry = _CuspElementEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 2, 2, 1)
)
cuspElementEntry.setIndexNames(
    (0, "CISCO-USP-MIB", "cuspServerGroupIndex"),
    (0, "CISCO-USP-MIB", "cuspElementIndex"),
)
if mibBuilder.loadTexts:
    cuspElementEntry.setStatus("current")
if mibBuilder.loadTexts:
    cuspElementEntry.setDescription("An entry (conceptual row) in the cuspElementTable.")
_CuspElementIndex_Type = Unsigned32
_CuspElementIndex_Object = MibTableColumn
cuspElementIndex = _CuspElementIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 2, 2, 1, 1),
    _CuspElementIndex_Type()
)
cuspElementIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cuspElementIndex.setStatus("current")
if mibBuilder.loadTexts:
    cuspElementIndex.setDescription("A unique value, greater than zero, for each element.")


class _CuspElementName_Type(OctetString):
    """Custom type cuspElementName based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CuspElementName_Type.__name__ = "OctetString"
_CuspElementName_Object = MibTableColumn
cuspElementName = _CuspElementName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 2, 2, 1, 2),
    _CuspElementName_Type()
)
cuspElementName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspElementName.setStatus("current")
if mibBuilder.loadTexts:
    cuspElementName.setDescription("This object gives the Server group element ID.")


class _CuspElementStatus_Type(Integer32):
    """Custom type cuspElementStatus based on Integer32"""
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


_CuspElementStatus_Type.__name__ = "Integer32"
_CuspElementStatus_Object = MibTableColumn
cuspElementStatus = _CuspElementStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 2, 2, 1, 3),
    _CuspElementStatus_Type()
)
cuspElementStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspElementStatus.setStatus("current")
if mibBuilder.loadTexts:
    cuspElementStatus.setDescription("This object gives the server group element status. 'up' - Server group element is up. 'down' - Server group element is down.")
_CuspElementQValue_Type = OctetString
_CuspElementQValue_Object = MibTableColumn
cuspElementQValue = _CuspElementQValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 2, 2, 1, 4),
    _CuspElementQValue_Type()
)
cuspElementQValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspElementQValue.setStatus("current")
if mibBuilder.loadTexts:
    cuspElementQValue.setDescription("This object gives the Q value of the server group element. Q value is a real number that specifies the priority of the server group element with respect to others in the server group. Q value range is 0.0 to 1.0.")


class _CuspElementWeight_Type(Integer32):
    """Custom type cuspElementWeight based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CuspElementWeight_Type.__name__ = "Integer32"
_CuspElementWeight_Object = MibTableColumn
cuspElementWeight = _CuspElementWeight_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 2, 2, 1, 5),
    _CuspElementWeight_Type()
)
cuspElementWeight.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspElementWeight.setStatus("current")
if mibBuilder.loadTexts:
    cuspElementWeight.setDescription("This object gives the weight of the server group element. Weight is used for load balancing between server group elements.")
_CuspElementPort_Type = Integer32
_CuspElementPort_Object = MibTableColumn
cuspElementPort = _CuspElementPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 2, 2, 1, 6),
    _CuspElementPort_Type()
)
cuspElementPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspElementPort.setStatus("current")
if mibBuilder.loadTexts:
    cuspElementPort.setDescription("This object gives the port number of the server group element.")


class _CuspElementTransport_Type(Integer32):
    """Custom type cuspElementTransport based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("udp", 1),
          ("tcp", 2),
          ("tls", 3))
    )


_CuspElementTransport_Type.__name__ = "Integer32"
_CuspElementTransport_Object = MibTableColumn
cuspElementTransport = _CuspElementTransport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 2, 2, 1, 7),
    _CuspElementTransport_Type()
)
cuspElementTransport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspElementTransport.setStatus("current")
if mibBuilder.loadTexts:
    cuspElementTransport.setDescription("This object gives the transport type of the server group element. Transport type can be udp,tcp or tls.")
_CuspElementTotalCalls_Type = Unsigned32
_CuspElementTotalCalls_Object = MibTableColumn
cuspElementTotalCalls = _CuspElementTotalCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 2, 2, 1, 8),
    _CuspElementTotalCalls_Type()
)
cuspElementTotalCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspElementTotalCalls.setStatus("current")
if mibBuilder.loadTexts:
    cuspElementTotalCalls.setDescription("This object gives the total routed calls to the server group element.")
_CuspElementFailedCalls_Type = Unsigned32
_CuspElementFailedCalls_Object = MibTableColumn
cuspElementFailedCalls = _CuspElementFailedCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 2, 2, 1, 9),
    _CuspElementFailedCalls_Type()
)
cuspElementFailedCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuspElementFailedCalls.setStatus("current")
if mibBuilder.loadTexts:
    cuspElementFailedCalls.setDescription("This object gives the total failed calls on the server group element.")
_CuspNotifControlInfo_ObjectIdentity = ObjectIdentity
cuspNotifControlInfo = _CuspNotifControlInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 3)
)


class _CuspNotifSeverity_Type(Integer32):
    """Custom type cuspNotifSeverity based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("error", 1),
          ("warning", 2),
          ("informational", 3))
    )


_CuspNotifSeverity_Type.__name__ = "Integer32"
_CuspNotifSeverity_Object = MibScalar
cuspNotifSeverity = _CuspNotifSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 3, 1),
    _CuspNotifSeverity_Type()
)
cuspNotifSeverity.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cuspNotifSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cuspNotifSeverity.setDescription("The classification on the event severity. 'error' - Significant problem. 'warning' - Not immediately significant. 'informational' - Information only.")


class _CuspNotifDetail_Type(OctetString):
    """Custom type cuspNotifDetail based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CuspNotifDetail_Type.__name__ = "OctetString"
_CuspNotifDetail_Object = MibScalar
cuspNotifDetail = _CuspNotifDetail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 3, 2),
    _CuspNotifDetail_Type()
)
cuspNotifDetail.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cuspNotifDetail.setStatus("current")
if mibBuilder.loadTexts:
    cuspNotifDetail.setDescription("This object gives the detailed information on error encountered.")
_CuspSystemStateAlertEnable_Type = TruthValue
_CuspSystemStateAlertEnable_Object = MibScalar
cuspSystemStateAlertEnable = _CuspSystemStateAlertEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 3, 3),
    _CuspSystemStateAlertEnable_Type()
)
cuspSystemStateAlertEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cuspSystemStateAlertEnable.setStatus("current")
if mibBuilder.loadTexts:
    cuspSystemStateAlertEnable.setDescription("This variable controls generation of cuspSystemStateAlert. When this is 'true', generation of Notification is enabled and when this variable is 'false', generation of Notification is disabled.")
_CuspServerGroupAlertEnable_Type = TruthValue
_CuspServerGroupAlertEnable_Object = MibScalar
cuspServerGroupAlertEnable = _CuspServerGroupAlertEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 3, 4),
    _CuspServerGroupAlertEnable_Type()
)
cuspServerGroupAlertEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cuspServerGroupAlertEnable.setStatus("current")
if mibBuilder.loadTexts:
    cuspServerGroupAlertEnable.setDescription("This variable controls the generation of cuspServerGroupAlert.")
_CuspServerGroupElementAlertEnable_Type = TruthValue
_CuspServerGroupElementAlertEnable_Object = MibScalar
cuspServerGroupElementAlertEnable = _CuspServerGroupElementAlertEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 3, 5),
    _CuspServerGroupElementAlertEnable_Type()
)
cuspServerGroupElementAlertEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cuspServerGroupElementAlertEnable.setStatus("current")
if mibBuilder.loadTexts:
    cuspServerGroupElementAlertEnable.setDescription("This variable controls the generation of cuspServerGroupElementAlert")
_CuspLicenseExceededAlertEnable_Type = TruthValue
_CuspLicenseExceededAlertEnable_Object = MibScalar
cuspLicenseExceededAlertEnable = _CuspLicenseExceededAlertEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 3, 6),
    _CuspLicenseExceededAlertEnable_Type()
)
cuspLicenseExceededAlertEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cuspLicenseExceededAlertEnable.setStatus("current")
if mibBuilder.loadTexts:
    cuspLicenseExceededAlertEnable.setDescription("This variable controls the generation of cuspLicenseExceededAlert.")
_CuspLicenseStateAlertEnable_Type = TruthValue
_CuspLicenseStateAlertEnable_Object = MibScalar
cuspLicenseStateAlertEnable = _CuspLicenseStateAlertEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 3, 7),
    _CuspLicenseStateAlertEnable_Type()
)
cuspLicenseStateAlertEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cuspLicenseStateAlertEnable.setStatus("current")
if mibBuilder.loadTexts:
    cuspLicenseStateAlertEnable.setDescription("This variable controls the generation of cuspLicenseStateAlert.")
_CuspExtensiveLoggingAlertEnable_Type = TruthValue
_CuspExtensiveLoggingAlertEnable_Object = MibScalar
cuspExtensiveLoggingAlertEnable = _CuspExtensiveLoggingAlertEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 3, 8),
    _CuspExtensiveLoggingAlertEnable_Type()
)
cuspExtensiveLoggingAlertEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cuspExtensiveLoggingAlertEnable.setStatus("current")
if mibBuilder.loadTexts:
    cuspExtensiveLoggingAlertEnable.setDescription("This variable controls the generation of cuspExtensiveLoggingAlert.")
_CuspDiskSpaceThresholdAlertEnable_Type = TruthValue
_CuspDiskSpaceThresholdAlertEnable_Object = MibScalar
cuspDiskSpaceThresholdAlertEnable = _CuspDiskSpaceThresholdAlertEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 3, 9),
    _CuspDiskSpaceThresholdAlertEnable_Type()
)
cuspDiskSpaceThresholdAlertEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cuspDiskSpaceThresholdAlertEnable.setStatus("current")
if mibBuilder.loadTexts:
    cuspDiskSpaceThresholdAlertEnable.setDescription("This variable controls the generation of cuspDiskSpaceThresholdAlert.")
_CuspMemoryThresholdAlertEnable_Type = TruthValue
_CuspMemoryThresholdAlertEnable_Object = MibScalar
cuspMemoryThresholdAlertEnable = _CuspMemoryThresholdAlertEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 3, 10),
    _CuspMemoryThresholdAlertEnable_Type()
)
cuspMemoryThresholdAlertEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cuspMemoryThresholdAlertEnable.setStatus("current")
if mibBuilder.loadTexts:
    cuspMemoryThresholdAlertEnable.setDescription("This variable controls the generation of cuspMemoryThresholdAlert.")
_CuspBackupProcessFailAlertEnable_Type = TruthValue
_CuspBackupProcessFailAlertEnable_Object = MibScalar
cuspBackupProcessFailAlertEnable = _CuspBackupProcessFailAlertEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 3, 11),
    _CuspBackupProcessFailAlertEnable_Type()
)
cuspBackupProcessFailAlertEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cuspBackupProcessFailAlertEnable.setStatus("current")
if mibBuilder.loadTexts:
    cuspBackupProcessFailAlertEnable.setDescription("This variable controls the generation of cuspBackupProcessFailAlert notification.")
_CuspConnectionExceptionAlertEnable_Type = TruthValue
_CuspConnectionExceptionAlertEnable_Object = MibScalar
cuspConnectionExceptionAlertEnable = _CuspConnectionExceptionAlertEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 3, 12),
    _CuspConnectionExceptionAlertEnable_Type()
)
cuspConnectionExceptionAlertEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cuspConnectionExceptionAlertEnable.setStatus("current")
if mibBuilder.loadTexts:
    cuspConnectionExceptionAlertEnable.setDescription("This variable controls the generation of cuspConnectionExceptionAlert.")
_CuspSipMessageQueueOverflowAlertEnable_Type = TruthValue
_CuspSipMessageQueueOverflowAlertEnable_Object = MibScalar
cuspSipMessageQueueOverflowAlertEnable = _CuspSipMessageQueueOverflowAlertEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 1, 3, 13),
    _CuspSipMessageQueueOverflowAlertEnable_Type()
)
cuspSipMessageQueueOverflowAlertEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cuspSipMessageQueueOverflowAlertEnable.setStatus("current")
if mibBuilder.loadTexts:
    cuspSipMessageQueueOverflowAlertEnable.setDescription("This variable controls the generation of cuspSipMessageQueueOverflowAlert")
_CiscoUspMIBConform_ObjectIdentity = ObjectIdentity
ciscoUspMIBConform = _CiscoUspMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 2)
)
_CiscoUspMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoUspMIBCompliances = _CiscoUspMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 2, 1)
)
_CiscoUspMIBGroups_ObjectIdentity = ObjectIdentity
ciscoUspMIBGroups = _CiscoUspMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 2, 2)
)

# Managed Objects groups

ciscoUspMIBMainObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 2, 2, 1)
)
ciscoUspMIBMainObjectGroup.setObjects(
      *(("CISCO-USP-MIB", "cuspLicenseLimit"),
        ("CISCO-USP-MIB", "cuspLastCounterResetTime"),
        ("CISCO-USP-MIB", "cuspTotalCalls"),
        ("CISCO-USP-MIB", "cuspTotalFailedCalls"),
        ("CISCO-USP-MIB", "cuspCPS"),
        ("CISCO-USP-MIB", "cuspAvgCPSOneMin"),
        ("CISCO-USP-MIB", "cuspMaxCPSOneMin"),
        ("CISCO-USP-MIB", "cuspDroppedCallsOneSec"),
        ("CISCO-USP-MIB", "cuspAvgDroppedCPSOneMin"),
        ("CISCO-USP-MIB", "cuspMaxDroppedCPSOneMin"),
        ("CISCO-USP-MIB", "cuspCallsRoutedOneSec"),
        ("CISCO-USP-MIB", "cuspAvgCallsRoutedOneMin"),
        ("CISCO-USP-MIB", "cuspMaxCallsRoutedOneMin"),
        ("CISCO-USP-MIB", "cuspCallsDroppedExceedingLicense"),
        ("CISCO-USP-MIB", "cuspSystemState"),
        ("CISCO-USP-MIB", "cuspSystemUpTime"),
        ("CISCO-USP-MIB", "cuspNoOfMessagesRecieved"),
        ("CISCO-USP-MIB", "cuspSmartAgentState"),
        ("CISCO-USP-MIB", "cuspStrayMessageCount"),
        ("CISCO-USP-MIB", "cuspConfiguredMemory"),
        ("CISCO-USP-MIB", "cuspMemoryUsed"),
        ("CISCO-USP-MIB", "cuspSystemStateAlertEnable"),
        ("CISCO-USP-MIB", "cuspServerGroupAlertEnable"),
        ("CISCO-USP-MIB", "cuspDiskSpaceThresholdAlertEnable"),
        ("CISCO-USP-MIB", "cuspBackupProcessFailAlertEnable"),
        ("CISCO-USP-MIB", "cuspExtensiveLoggingAlertEnable"),
        ("CISCO-USP-MIB", "cuspMemoryThresholdValue"),
        ("CISCO-USP-MIB", "cuspDiskSpaceThresholdValue"),
        ("CISCO-USP-MIB", "cuspServerGroupName"),
        ("CISCO-USP-MIB", "cuspServerGroupNetwork"),
        ("CISCO-USP-MIB", "cuspServerGroupStatus"),
        ("CISCO-USP-MIB", "cuspElementName"),
        ("CISCO-USP-MIB", "cuspElementStatus"),
        ("CISCO-USP-MIB", "cuspElementQValue"),
        ("CISCO-USP-MIB", "cuspElementWeight"),
        ("CISCO-USP-MIB", "cuspElementTransport"),
        ("CISCO-USP-MIB", "cuspElementTotalCalls"),
        ("CISCO-USP-MIB", "cuspElementFailedCalls"),
        ("CISCO-USP-MIB", "cuspNotifSeverity"),
        ("CISCO-USP-MIB", "cuspNotifDetail"),
        ("CISCO-USP-MIB", "cuspLicenseExceededAlertEnable"),
        ("CISCO-USP-MIB", "cuspServerGroupPingStatus"),
        ("CISCO-USP-MIB", "cuspServerGroupLBType"),
        ("CISCO-USP-MIB", "cuspDiskSpaceUsed"),
        ("CISCO-USP-MIB", "cuspElementPort"),
        ("CISCO-USP-MIB", "cuspServerGroupElementAlertEnable"),
        ("CISCO-USP-MIB", "cuspLicenseStateAlertEnable"),
        ("CISCO-USP-MIB", "cuspMemoryThresholdAlertEnable"),
        ("CISCO-USP-MIB", "cuspConnectionExceptionAlertEnable"),
        ("CISCO-USP-MIB", "cuspSipMessageQueueOverflowAlertEnable"),
        ("CISCO-USP-MIB", "cuspLicenseState"))
)
if mibBuilder.loadTexts:
    ciscoUspMIBMainObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUspMIBMainObjectGroup.setDescription("A collection of objects providing information on CUSP system parameters.")


# Notification objects

cuspSystemStateAlert = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 0, 1)
)
cuspSystemStateAlert.setObjects(
      *(("CISCO-USP-MIB", "cuspNotifSeverity"),
        ("CISCO-USP-MIB", "cuspNotifDetail"),
        ("CISCO-USP-MIB", "cuspSystemState"))
)
if mibBuilder.loadTexts:
    cuspSystemStateAlert.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cuspSystemStateAlert.setDescription("This notification is generated when the CUSP system goes up/down. This notification can be enabled/disabled by setting cuspSystemStateAlertEnable.")

cuspServerGroupElementAlert = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 0, 2)
)
cuspServerGroupElementAlert.setObjects(
      *(("CISCO-USP-MIB", "cuspNotifSeverity"),
        ("CISCO-USP-MIB", "cuspElementName"),
        ("CISCO-USP-MIB", "cuspElementStatus"))
)
if mibBuilder.loadTexts:
    cuspServerGroupElementAlert.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cuspServerGroupElementAlert.setDescription("This notification is generated when server group element status changes. This notification can be enabled/disabled by setting cuspServerGroupElementAlertEnable.")

cuspServerGroupAlert = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 0, 3)
)
cuspServerGroupAlert.setObjects(
      *(("CISCO-USP-MIB", "cuspNotifSeverity"),
        ("CISCO-USP-MIB", "cuspServerGroupName"),
        ("CISCO-USP-MIB", "cuspServerGroupStatus"))
)
if mibBuilder.loadTexts:
    cuspServerGroupAlert.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cuspServerGroupAlert.setDescription("This notification is generated when all the elements in the server group goes down or when any one element in the server group comes up after all the elements in the group were down. This notification can be enabled/disabled by setting cuspServerGroupAlertEnable.")

cuspMemoryThresholdAlert = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 0, 4)
)
cuspMemoryThresholdAlert.setObjects(
      *(("CISCO-USP-MIB", "cuspNotifSeverity"),
        ("CISCO-USP-MIB", "cuspMemoryThresholdValue"),
        ("CISCO-USP-MIB", "cuspConfiguredMemory"),
        ("CISCO-USP-MIB", "cuspMemoryUsed"))
)
if mibBuilder.loadTexts:
    cuspMemoryThresholdAlert.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cuspMemoryThresholdAlert.setDescription("This notification is generated when CUSP memory usage exceeds the cuspMemoryThresholdValue. This notification can be enabled/disabled by setting cuspMemoryThresholdAlertEnable.")

cuspLicenseExceededAlert = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 0, 5)
)
cuspLicenseExceededAlert.setObjects(
      *(("CISCO-USP-MIB", "cuspNotifSeverity"),
        ("CISCO-USP-MIB", "cuspCPS"),
        ("CISCO-USP-MIB", "cuspLicenseLimit"))
)
if mibBuilder.loadTexts:
    cuspLicenseExceededAlert.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cuspLicenseExceededAlert.setDescription("This notification is generated when average CPS exceeds cuspLicenseLimit. This notification can be enabled/disabled by setting cuspLicenseExceededAlertEnable.")

cuspLicenseStateAlert = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 0, 6)
)
cuspLicenseStateAlert.setObjects(
      *(("CISCO-USP-MIB", "cuspNotifSeverity"),
        ("CISCO-USP-MIB", "cuspLicenseState"))
)
if mibBuilder.loadTexts:
    cuspLicenseStateAlert.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cuspLicenseStateAlert.setDescription("This notification is generated when CUSP license state changes. This notification can be enabled/disabled by setting cuspLicenseStateAlertEnable.")

cuspExtensiveLoggingAlert = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 0, 7)
)
cuspExtensiveLoggingAlert.setObjects(
      *(("CISCO-USP-MIB", "cuspNotifSeverity"),
        ("CISCO-USP-MIB", "cuspNotifDetail"))
)
if mibBuilder.loadTexts:
    cuspExtensiveLoggingAlert.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cuspExtensiveLoggingAlert.setDescription("This notification is generated when extensive debug level logging is enabled in CUSP. Extensive logging might impact the performance and system stability. This notification can be enabled/disabled by setting cuspExtensiveLoggingAlertEnable.")

cuspDiskSpaceThresholdAlert = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 0, 8)
)
cuspDiskSpaceThresholdAlert.setObjects(
      *(("CISCO-USP-MIB", "cuspNotifSeverity"),
        ("CISCO-USP-MIB", "cuspDiskSpaceThresholdValue"),
        ("CISCO-USP-MIB", "cuspDiskSpaceUsed"))
)
if mibBuilder.loadTexts:
    cuspDiskSpaceThresholdAlert.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cuspDiskSpaceThresholdAlert.setDescription("This notification is generated when the CUSP Disk usage exceeds the cuspDiskSpaceThresholdValue. This notification can be enabled/disabled by setting cuspDiskSpaceThresholdAlertEnable.")

cuspBackupProcessFailAlert = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 0, 9)
)
cuspBackupProcessFailAlert.setObjects(
      *(("CISCO-USP-MIB", "cuspNotifSeverity"),
        ("CISCO-USP-MIB", "cuspNotifDetail"))
)
if mibBuilder.loadTexts:
    cuspBackupProcessFailAlert.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cuspBackupProcessFailAlert.setDescription("This notification is generated when back up process fails. This notification can be enabled/disabled by setting cuspBackupProcessFailAlertEnable.")

cuspConnectionExceptionAlert = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 0, 10)
)
cuspConnectionExceptionAlert.setObjects(
      *(("CISCO-USP-MIB", "cuspNotifSeverity"),
        ("CISCO-USP-MIB", "cuspNotifDetail"))
)
if mibBuilder.loadTexts:
    cuspConnectionExceptionAlert.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cuspConnectionExceptionAlert.setDescription("This notification is generated when a connection exception occurs. This notification can be enabled/disabled by setting cuspConnectionExceptionAlertEnable.")

cuspSipMessageQueueOverflowAlert = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 0, 11)
)
cuspSipMessageQueueOverflowAlert.setObjects(
      *(("CISCO-USP-MIB", "cuspNotifSeverity"),
        ("CISCO-USP-MIB", "cuspNotifDetail"))
)
if mibBuilder.loadTexts:
    cuspSipMessageQueueOverflowAlert.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cuspSipMessageQueueOverflowAlert.setDescription("This notification is generated when CUSP system queues gets full. Queue full indicates CUSP is either over loaded or encountering network issues. This notification can be enabled/disabled by setting cuspSipMessageQueueOverflowAlertEnable.")


# Notifications groups

ciscoUspMIBNotifyGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 2, 2, 2)
)
ciscoUspMIBNotifyGroup.setObjects(
      *(("CISCO-USP-MIB", "cuspSystemStateAlert"),
        ("CISCO-USP-MIB", "cuspBackupProcessFailAlert"),
        ("CISCO-USP-MIB", "cuspDiskSpaceThresholdAlert"),
        ("CISCO-USP-MIB", "cuspConnectionExceptionAlert"),
        ("CISCO-USP-MIB", "cuspServerGroupElementAlert"),
        ("CISCO-USP-MIB", "cuspServerGroupAlert"),
        ("CISCO-USP-MIB", "cuspMemoryThresholdAlert"),
        ("CISCO-USP-MIB", "cuspLicenseExceededAlert"),
        ("CISCO-USP-MIB", "cuspExtensiveLoggingAlert"),
        ("CISCO-USP-MIB", "cuspSipMessageQueueOverflowAlert"),
        ("CISCO-USP-MIB", "cuspLicenseStateAlert"))
)
if mibBuilder.loadTexts:
    ciscoUspMIBNotifyGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUspMIBNotifyGroup.setDescription("A collection of notifications that are generated by the CUSP.")


# Agent capabilities


# Module compliance

ciscoUspMIBModuleCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 827, 2, 1, 1)
)
ciscoUspMIBModuleCompliance.setObjects(
      *(("CISCO-USP-MIB", "ciscoUspMIBMainObjectGroup"),
        ("CISCO-USP-MIB", "ciscoUspMIBNotifyGroup"))
)
if mibBuilder.loadTexts:
    ciscoUspMIBModuleCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUspMIBModuleCompliance.setDescription("The compliance statement for entities which implement the Cisco USP MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-USP-MIB",
    **{"ciscoUspMIB": ciscoUspMIB,
       "ciscoUspMIBNotifs": ciscoUspMIBNotifs,
       "cuspSystemStateAlert": cuspSystemStateAlert,
       "cuspServerGroupElementAlert": cuspServerGroupElementAlert,
       "cuspServerGroupAlert": cuspServerGroupAlert,
       "cuspMemoryThresholdAlert": cuspMemoryThresholdAlert,
       "cuspLicenseExceededAlert": cuspLicenseExceededAlert,
       "cuspLicenseStateAlert": cuspLicenseStateAlert,
       "cuspExtensiveLoggingAlert": cuspExtensiveLoggingAlert,
       "cuspDiskSpaceThresholdAlert": cuspDiskSpaceThresholdAlert,
       "cuspBackupProcessFailAlert": cuspBackupProcessFailAlert,
       "cuspConnectionExceptionAlert": cuspConnectionExceptionAlert,
       "cuspSipMessageQueueOverflowAlert": cuspSipMessageQueueOverflowAlert,
       "ciscoUspMIBObjects": ciscoUspMIBObjects,
       "cuspScalar": cuspScalar,
       "cuspLastCounterResetTime": cuspLastCounterResetTime,
       "cuspSystemState": cuspSystemState,
       "cuspSystemUpTime": cuspSystemUpTime,
       "cuspLicenseLimit": cuspLicenseLimit,
       "cuspLicenseState": cuspLicenseState,
       "cuspSmartAgentState": cuspSmartAgentState,
       "cuspConfiguredMemory": cuspConfiguredMemory,
       "cuspMemoryUsed": cuspMemoryUsed,
       "cuspDiskSpaceUsed": cuspDiskSpaceUsed,
       "cuspCallStats": cuspCallStats,
       "cuspTotalCalls": cuspTotalCalls,
       "cuspTotalFailedCalls": cuspTotalFailedCalls,
       "cuspCPS": cuspCPS,
       "cuspAvgCPSOneMin": cuspAvgCPSOneMin,
       "cuspMaxCPSOneMin": cuspMaxCPSOneMin,
       "cuspDroppedCallsOneSec": cuspDroppedCallsOneSec,
       "cuspAvgDroppedCPSOneMin": cuspAvgDroppedCPSOneMin,
       "cuspMaxDroppedCPSOneMin": cuspMaxDroppedCPSOneMin,
       "cuspCallsRoutedOneSec": cuspCallsRoutedOneSec,
       "cuspAvgCallsRoutedOneMin": cuspAvgCallsRoutedOneMin,
       "cuspMaxCallsRoutedOneMin": cuspMaxCallsRoutedOneMin,
       "cuspCallsDroppedExceedingLicense": cuspCallsDroppedExceedingLicense,
       "cuspMessageStats": cuspMessageStats,
       "cuspStrayMessageCount": cuspStrayMessageCount,
       "cuspNoOfMessagesRecieved": cuspNoOfMessagesRecieved,
       "cuspThresholdValues": cuspThresholdValues,
       "cuspDiskSpaceThresholdValue": cuspDiskSpaceThresholdValue,
       "cuspMemoryThresholdValue": cuspMemoryThresholdValue,
       "cuspTable": cuspTable,
       "cuspServerGroupTable": cuspServerGroupTable,
       "cuspServerGroupEntry": cuspServerGroupEntry,
       "cuspServerGroupIndex": cuspServerGroupIndex,
       "cuspServerGroupName": cuspServerGroupName,
       "cuspServerGroupNetwork": cuspServerGroupNetwork,
       "cuspServerGroupStatus": cuspServerGroupStatus,
       "cuspServerGroupPingStatus": cuspServerGroupPingStatus,
       "cuspServerGroupLBType": cuspServerGroupLBType,
       "cuspElementTable": cuspElementTable,
       "cuspElementEntry": cuspElementEntry,
       "cuspElementIndex": cuspElementIndex,
       "cuspElementName": cuspElementName,
       "cuspElementStatus": cuspElementStatus,
       "cuspElementQValue": cuspElementQValue,
       "cuspElementWeight": cuspElementWeight,
       "cuspElementPort": cuspElementPort,
       "cuspElementTransport": cuspElementTransport,
       "cuspElementTotalCalls": cuspElementTotalCalls,
       "cuspElementFailedCalls": cuspElementFailedCalls,
       "cuspNotifControlInfo": cuspNotifControlInfo,
       "cuspNotifSeverity": cuspNotifSeverity,
       "cuspNotifDetail": cuspNotifDetail,
       "cuspSystemStateAlertEnable": cuspSystemStateAlertEnable,
       "cuspServerGroupAlertEnable": cuspServerGroupAlertEnable,
       "cuspServerGroupElementAlertEnable": cuspServerGroupElementAlertEnable,
       "cuspLicenseExceededAlertEnable": cuspLicenseExceededAlertEnable,
       "cuspLicenseStateAlertEnable": cuspLicenseStateAlertEnable,
       "cuspExtensiveLoggingAlertEnable": cuspExtensiveLoggingAlertEnable,
       "cuspDiskSpaceThresholdAlertEnable": cuspDiskSpaceThresholdAlertEnable,
       "cuspMemoryThresholdAlertEnable": cuspMemoryThresholdAlertEnable,
       "cuspBackupProcessFailAlertEnable": cuspBackupProcessFailAlertEnable,
       "cuspConnectionExceptionAlertEnable": cuspConnectionExceptionAlertEnable,
       "cuspSipMessageQueueOverflowAlertEnable": cuspSipMessageQueueOverflowAlertEnable,
       "ciscoUspMIBConform": ciscoUspMIBConform,
       "ciscoUspMIBCompliances": ciscoUspMIBCompliances,
       "ciscoUspMIBModuleCompliance": ciscoUspMIBModuleCompliance,
       "ciscoUspMIBGroups": ciscoUspMIBGroups,
       "ciscoUspMIBMainObjectGroup": ciscoUspMIBMainObjectGroup,
       "ciscoUspMIBNotifyGroup": ciscoUspMIBNotifyGroup}
)
